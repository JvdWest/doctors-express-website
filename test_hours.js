// node test_hours.js
const assert = require('assert'), { status, isHoliday } = require('./docs/assets/site.js');
const at = s => status(Date.parse(s + '+02:00'));
assert.equal(at('2026-12-10T10:00').daysToGo, 53);
assert.equal(at('2027-01-31T23:59').daysToGo, 1);
assert.equal(at('2027-02-01T08:00').text, 'Opens today at 9:00');
assert.equal(at('2027-02-01T17:29').text, 'Open now until 17:30');
assert.equal(at('2027-02-01T17:30').text, 'Opens tomorrow at 9:00');
assert.equal(at('2027-02-06T14:59').text, 'Open now until 15:00');
assert.equal(at('2027-02-07T13:00').open, false);
assert.equal(at('2027-03-22T12:00').row, 'h'); // Human Rights Day, moved from Sunday
assert.equal(at('2027-03-26T12:00').row, 'h'); // Good Friday
assert.equal(at('2027-03-29T12:59').text, 'Open now until 13:00'); // Family Day
for (const d of [[2028, 3, 14], [2028, 3, 17]]) assert(isHoliday(Date.UTC(...d)));
console.log('ok');
