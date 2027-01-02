import test from "node:test";
import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import pg from "pg";
import { postJournal } from "../src/vyaparos/journal-service.js";

const { Pool } = pg;
const databaseUrl = process.env.DATABASE_URL;

test("real PostgreSQL journal persistence, idempotency, tenant isolation, rollback and reversal", {
  skip: !databaseUrl ? "DATABASE_URL is not configured; disposable PostgreSQL CI runs this test" : false
}, async () => {
  const pool = new Pool({ connectionString: databaseUrl, max: 8 });
  const ids = {
    owner: randomUUID(), otherOwner: randomUUID(),
    business: randomUUID(), otherBusiness: randomUUID(),
    period: randomUUID(), otherPeriod: randomUUID(),
    cash: randomUUID(), income: randomUUID(), foreignAccount: randomUUID()
  };
  const prefix = `vyaparos-it-${randomUUID()}`;

  try {
    await pool.query(
      "insert into accounts(id,email,password_hash) values ($1,$2,'test-only-hash'),($3,$4,'test-only-hash')",
      [ids.owner, `${prefix}-owner@example.invalid`, ids.otherOwner, `${prefix}-other@example.invalid`]
    );
    await pool.query(
      "insert into businesses(id,display_name,base_currency,created_by) values ($1,'Integration Test Business','INR',$2),($3,'Other Integration Business','INR',$4)",
      [ids.business, ids.owner, ids.otherBusiness, ids.otherOwner]
    );
    await pool.query(
      "insert into accounting_periods(id,business_id,period_name,start_date,end_date,created_by) values ($1,$2,'FY 2027','2027-01-01','2027-12-31',$3),($4,$5,'FY 2027','2027-01-01','2027-12-31',$6)",
      [ids.period, ids.business, ids.owner, ids.otherPeriod, ids.otherBusiness, ids.otherOwner]
    );
    await pool.query(
      "insert into accounting_accounts(id,business_id,account_code,account_name,account_type) values ($1,$2,'1000','Cash','ASSET'),($3,$2,'4000','Service Income','INCOME'),($4,$5,'1000','Other Cash','ASSET')",
      [ids.cash, ids.business, ids.income, ids.foreignAccount, ids.otherBusiness]
    );

    const input = (key, extra = {}) => ({
      period_id: ids.period,
      entry_number: `${prefix}-${key}`,
      entry_date: "2027-01-01",
      currency: "INR",
      description: "Integration test service receipt",
      idempotency_key: `${prefix}-${key}`,
      lines: [
        { account_id: ids.cash, debit_minor: 12500, credit_minor: 0, narration: "Cash received" },
        { account_id: ids.income, debit_minor: 0, credit_minor: 12500, narration: "Service income" }
      ],
      ...extra
    });

    const first = await postJournal(pool, ids.business, ids.owner, input("persist"));
    assert.equal(first.duplicate, false);
    assert.equal(first.entry.status, "POSTED");
    const stored = await pool.query(
      "select e.status,count(l.id)::int as line_count,coalesce(sum(l.debit_minor),0)::text as debits,coalesce(sum(l.credit_minor),0)::text as credits from journal_entries e join journal_lines l on l.business_id=e.business_id and l.journal_entry_id=e.id where e.business_id=$1 and e.id=$2 group by e.id",
      [ids.business, first.entry.id]
    );
    assert.equal(stored.rows[0].status, "POSTED");
    assert.equal(stored.rows[0].line_count, 2);
    assert.equal(stored.rows[0].debits, "12500");
    assert.equal(stored.rows[0].credits, "12500");

    const duplicate = await postJournal(pool, ids.business, ids.owner, input("persist"));
    assert.equal(duplicate.duplicate, true);
    assert.equal(duplicate.entry.id, first.entry.id);
    await assert.rejects(
      postJournal(pool, ids.business, ids.owner, input("persist", { description: "Changed payload" })),
      error => error.code === "IDEMPOTENCY_CONFLICT"
    );

    const concurrentInput = input("concurrent");
    const concurrent = await Promise.all([
      postJournal(pool, ids.business, ids.owner, concurrentInput),
      postJournal(pool, ids.business, ids.owner, concurrentInput)
    ]);
    assert.equal(concurrent.filter(result => result.duplicate === false).length, 1);
    assert.equal(concurrent.filter(result => result.duplicate === true).length, 1);
    const concurrentCount = await pool.query(
      "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
      [ids.business, concurrentInput.idempotency_key]
    );
    assert.equal(concurrentCount.rows[0].count, 1);

    const crossTenantInput = input("cross-tenant", {
      lines: [
        { account_id: ids.cash, debit_minor: 12500, credit_minor: 0 },
        { account_id: ids.foreignAccount, debit_minor: 0, credit_minor: 12500 }
      ]
    });
    await assert.rejects(
      postJournal(pool, ids.business, ids.owner, crossTenantInput),
      error => error.code === "JOURNAL_ACCOUNT_UNAVAILABLE"
    );
    const deniedCount = await pool.query(
      "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
      [ids.business, crossTenantInput.idempotency_key]
    );
    assert.equal(deniedCount.rows[0].count, 0);

    const triggerName = `vyaparos_it_fail_line_${randomUUID().replaceAll("-", "")}`;
    const functionName = `${triggerName}_fn`;
    await pool.query(`create function ${functionName}() returns trigger language plpgsql as $$ begin if new.narration = 'FORCE_INTEGRATION_ROLLBACK' then raise exception 'INTEGRATION_LINE_FAILURE'; end if; return new; end $$`);
    await pool.query(`create trigger ${triggerName} before insert on journal_lines for each row execute function ${functionName}()`);
    try {
      const rollbackInput = input("rollback", {
        lines: [
          { account_id: ids.cash, debit_minor: 12500, credit_minor: 0, narration: "FORCE_INTEGRATION_ROLLBACK" },
          { account_id: ids.income, debit_minor: 0, credit_minor: 12500, narration: "Service income" }
        ]
      });
      await assert.rejects(
        postJournal(pool, ids.business, ids.owner, rollbackInput),
        error => error.message.includes("INTEGRATION_LINE_FAILURE")
      );
      const rolledBack = await pool.query(
        "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
        [ids.business, rollbackInput.idempotency_key]
      );
      assert.equal(rolledBack.rows[0].count, 0);
    } finally {
      await pool.query(`drop trigger if exists ${triggerName} on journal_lines`);
      await pool.query(`drop function if exists ${functionName}()`);
    }

    const reversal = await postJournal(pool, ids.business, ids.owner, input("reversal", {
      description: "Exact reversal of original entry",
      reversal_of: first.entry.id,
      lines: [
        { account_id: ids.cash, debit_minor: 0, credit_minor: 12500, narration: "Reverse cash" },
        { account_id: ids.income, debit_minor: 12500, credit_minor: 0, narration: "Reverse income" }
      ]
    }));
    assert.equal(reversal.entry.status, "POSTED");
    assert.equal(reversal.entry.reversal_of, first.entry.id);
    await assert.rejects(
      postJournal(pool, ids.business, ids.owner, input("second-reversal", {
        reversal_of: first.entry.id,
        lines: [
          { account_id: ids.cash, debit_minor: 0, credit_minor: 12500 },
          { account_id: ids.income, debit_minor: 12500, credit_minor: 0 }
        ]
      })),
      error => error.code === "JOURNAL_CONFLICT"
    );
  } finally {
    await pool.end();
  }
});
