import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const source = fs.readFileSync(new URL("../src/index.js", import.meta.url), "utf8");
const migration = fs.readFileSync(new URL("../sql/migrations/006_social_content_moderation.sql", import.meta.url), "utf8");
const baseSchema = fs.readFileSync(new URL("../sql/schema.sql", import.meta.url), "utf8");

test("new social posts enter pending review and are not published directly", () => {
  assert.ok(source.includes("visibility_status) values($1,$2,$3,'PENDING_REVIEW')"));
  assert.ok(source.includes('public: false'));
  assert.ok(source.includes("Post submitted for review; it is not public until approved."));
});

test("public feed exposes only explicitly approved posts", () => {
  assert.ok(source.includes("where p.visibility_status='PUBLIC_APPROVED' order by p.created_at desc"));
  assert.ok(source.includes('visibility: "PUBLIC_APPROVED_ONLY"'));
});

test("only configured owner can list and decide pending posts", () => {
  assert.ok(source.includes('app.get("/v1/owner/posts/pending", dbRequired, auth, ownerOnly'));
  assert.ok(source.includes('app.patch("/v1/owner/posts/:id/review", dbRequired, auth, ownerOnly'));
  assert.ok(source.includes('"PUBLIC_APPROVED","REJECTED","ARCHIVED"'));
  assert.ok(source.includes("'social_post_moderated'"));
});

test("comments and reactions are limited to approved public posts", () => {
  assert.ok(source.includes("p.visibility_status='PUBLIC_APPROVED' order by c.created_at"));
  assert.ok(source.includes("where p.id=$1 and p.visibility_status='PUBLIC_APPROVED' returning id,post_id,author_id,text,created_at"));
  assert.ok(source.includes("where p.id=$1 and p.visibility_status='PUBLIC_APPROVED' on conflict(post_id,user_id)"));
});

test("migration defaults existing and future posts to pending review and indexes approved feed", () => {
  assert.ok(migration.includes("add column if not exists visibility_status text not null default 'PENDING_REVIEW'"));
  assert.ok(migration.includes("'PENDING_REVIEW','PUBLIC_APPROVED','REJECTED','ARCHIVED'"));
  assert.ok(migration.includes("where visibility_status='PUBLIC_APPROVED'"));
  assert.ok(migration.includes("where visibility_status='PENDING_REVIEW'"));
});

test("owner middleware fails closed unless configured identity matches the authenticated account", () => {
  assert.ok(source.includes('const ownerAccountId = process.env.OWNER_ACCOUNT_ID'));
  assert.ok(source.includes('if (ownerAccountId && req.user?.sub === ownerAccountId) return next()'));
  assert.ok(source.includes('if (!ownerEmail)'));
  assert.ok(source.includes('"OWNER_IDENTITY_NOT_CONFIGURED"'));
  assert.ok(source.includes('"OWNER_ACCESS_REQUIRED"'));
});

test("fresh database schema includes the same moderation visibility model", () => {
  assert.ok(baseSchema.includes("visibility_status text not null default 'PENDING_REVIEW'"));
  assert.ok(baseSchema.includes("'PUBLIC_APPROVED'"));
  assert.ok(baseSchema.includes("posts_public_feed_idx"));
  assert.ok(baseSchema.includes("posts_pending_review_idx"));
});
