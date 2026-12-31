'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const {cast,notes}=require('../scripts/release-photo');

test('release photos honor pinned residents and support land and water',()=>{
  const authors=['dev1','dev2'];
  const people=cast('org/repo',authors,{theme:'desert',assign:{dev1:'camel'}});
  assert.deepEqual(people.map(p=>p.login),authors);
  assert.equal(people[0].animal.id,'camel');
  assert.ok(cast('org/repo',authors,{theme:'lagoon'})[1].animal.pixels);
});

test('notes include a safe attachment URL for every page, including the empty photo',()=>{
  const lines=notes('org/repo','team/v1 (rc)',25);
  assert.equal(lines.match(/!\[/g).length,3);
  assert.match(lines,/team%2Fv1%20%28rc%29\/mergewild-03.png/);
  assert.match(notes('org/repo','v1',0),/mergewild-01.png/);
});
