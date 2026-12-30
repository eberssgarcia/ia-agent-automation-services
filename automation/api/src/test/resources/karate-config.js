function fn() {
  var env = (karate.env || 'qa').toLowerCase();
  if (['dev', 'qa', 'prd'].indexOf(env) === -1) {
    throw new Error('Ambiente no permitido. Use DEV, QA o PRD');
  }
  var config = karate.read('classpath:config/' + env + '.json');
  var key = env.toUpperCase() + '_BASE_URL';
  var url = java.lang.System.getenv(key) || config.baseUrl;
  if (env === 'prd' && (java.lang.System.getenv('GITHUB_EVENT_NAME') == 'schedule' ||
      url !== 'https://jsonplaceholder.typicode.com')) {
    throw new Error('PRD bloqueado. Solo se permite la demostración manual');
  }
  if (!url || !/^https?:\/\/[a-zA-Z0-9.-]+(:[0-9]+)?(\/[a-zA-Z0-9._~\/-]*)?$/.test(url)) {
    throw new Error('URL inválida. Revise ' + key);
  }
  config.baseUrl = url;
  karate.configure('connectTimeout', 5000);
  karate.configure('readTimeout', 10000);
  karate.configure('headers', { Accept: 'application/json' });
  karate.configure('followRedirects', false);
  return config;
}
