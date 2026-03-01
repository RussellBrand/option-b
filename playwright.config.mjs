import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/browser',
  timeout: 30000,
  use: {
    baseURL: 'http://127.0.0.1:4174'
  },
  webServer: {
    command: 'python3 -m http.server 4174 --directory web',
    port: 4174,
    reuseExistingServer: true,
    timeout: 10000
  }
});
