import { defineConfig } from '@playwright/test';
const port = Number(process.env.CASEWORK_E2E_PORT || 5185);
if (!Number.isInteger(port) || port < 1024 || port > 65535) throw new Error('CASEWORK_E2E_PORT must be a local port from 1024 to 65535.');
const origin = `http://127.0.0.1:${port}`;
export default defineConfig({
  testDir: './e2e', fullyParallel: false, workers: 1,
  use: { baseURL: origin, viewport: { width: 1440, height: 1000 }, screenshot: 'only-on-failure', trace: 'retain-on-failure' },
  webServer: [
    { command: `npm run build && ../.venv/bin/python ../scripts/serve_e2e.py --port ${port}`, url: `${origin}/api/health`, reuseExistingServer: false },
  ],
});
