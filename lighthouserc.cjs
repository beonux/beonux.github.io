module.exports = {
  ci: {
    collect: {
      staticDistDir: './public',
      url: ['http://localhost/', 'http://localhost/fr/', 'http://localhost/tour/', 'http://localhost/live-usb/'],
      numberOfRuns: 3,
      settings: { chromeFlags: '--headless=new --disable-gpu' }
    },
    assert: {
      assertions: {
        'categories:performance': ['error', {minScore: 0.95, aggregationMethod: 'median'}],
        'categories:accessibility': ['error', {minScore: 1}],
        'categories:seo': ['error', {minScore: 1}],
        'categories:best-practices': ['error', {minScore: 1}],
        'largest-contentful-paint': ['error', {maxNumericValue: 2500, aggregationMethod: 'median'}],
        'cumulative-layout-shift': ['error', {maxNumericValue: 0.1, aggregationMethod: 'median'}]
      }
    },
    upload: {target: 'filesystem', outputDir: '.lighthouseci/reports'}
  }
};
