import test from "node:test";
import assert from "node:assert/strict";
import { getTrialBalance } from "../src/vyaparos/report-service.js";

const business="20000000-0000-4000-8000-000000000001";
const owner="10000000-0000-4000-8000-000000000001";

function poolWith(responses) {
  const calls=[];
  const client={
    async query(sql,params=[]) {
      calls.push({sql:sql.replace(/\\s+/g," ").trim(),params});
      const next=responses.shift();
      if(next instanceof Error) throw next;
      return next || {rows:[]};
    },
    release(){calls.push({sql:"release"});}
  };
  return {calls,connect:async()=>client};
}

test("trial balance is tenant-scoped, posted-only, and keeps integer totals exact", async()=>{
  const pool=poolWith([
    {rows:[]},
    {rows:[{role:"OWNER"}]},
    {rows:[
      {account_id:"a",account_code:"1000",account_name:"Cash",account_type:"ASSET",total_debit_minor:"9007199254740993",total_credit_minor:"0"},
      {account_id:"b",account_code:"4000",account_name:"Income",account_type:"INCOME",total_debit_minor:"0",total_credit_minor:"9007199254740993"}
    ]},
    {rows:[]}
  ]);
  const report=await getTrialBalance(pool,owner,business,"2027-01-01","INR");
  assert.equal(report.balanced,true);
  assert.equal(report.totals.total_debit_minor,"9007199254740993");
  assert.equal(report.totals.total_credit_minor,"9007199254740993");
  assert.equal(report.accounts[0].debit_balance_minor,"9007199254740993");
  assert.match(pool.calls[2].sql,/e.status='POSTED'/);
  assert.match(pool.calls[2].sql,/e.currency=\$2/);
  assert.equal(pool.calls.at(-2).sql,"commit");
});

test("trial balance rejects non-members and rolls back",async()=>{
  const pool=poolWith([{rows:[]},{rows:[]}]);
  await assert.rejects(getTrialBalance(pool,owner,business,"2027-01-01","INR"),/BUSINESS_ACCESS_DENIED/);
  assert.equal(pool.calls.at(-2).sql,"rollback");
});

test("trial balance rejects invalid date or currency before connecting",async()=>{
  let connected=false;
  const pool={connect:async()=>{connected=true;throw new Error("unexpected");}};
  await assert.rejects(getTrialBalance(pool,owner,business,"2027-02-30","INR"),/INVALID_REPORT_DATE/);
  await assert.rejects(getTrialBalance(pool,owner,business,"2027-01-01","ZZZ"),/INVALID_REPORT_CURRENCY/);
  assert.equal(connected,false);
});
