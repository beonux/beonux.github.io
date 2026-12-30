// Measure every rendered directory, including the retired and noindex pages.
const fs = require('node:fs');
const path = require('node:path');
const config = require('../lighthouserc.cjs');
const publicDir = path.resolve(__dirname, '../public');
config.ci.collect.staticDistDir = publicDir;
config.ci.collect.url = fs.readdirSync(publicDir, {recursive:true})
  .filter(file => path.basename(file) === 'index.html' && !file.startsWith('.'))
  .sort().map(file => 'http://localhost/' + file.slice(0, -'index.html'.length));
module.exports = config;
