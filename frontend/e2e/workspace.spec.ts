import { test, expect } from '@playwright/test';

test('real corpus workflow: evidence, feedback, repeat, collection, export, persistence, settings', async ({ page }, testInfo) => {
  await page.goto('/');
  await page.getByLabel('Start with a synthetic example').selectOption('secured_driver_backpack');
  await page.getByRole('button', { name: 'Create matter →' }).click();
  await expect(page.getByRole('heading', { name: 'Arrested driver and a backpack in the car' })).toBeVisible();
  await page.getByRole('button', { name: 'Search collection →' }).click();
  const cards=page.locator('.case-card');
  await expect(cards).toHaveCount(3);
  await cards.first().getByRole('button', { name: 'Inspect evidence' }).click();
  await expect(page.locator('dialog blockquote').first()).toContainText(/\w{8}/);
  await expect(page.getByRole('link', { name: 'Open official opinion' })).toHaveAttribute('href', /govinfo.gov|tile.loc.gov/);
  await page.getByRole('button', { name: 'Close source inspection' }).click();
  await cards.first().getByRole('button', { name: 'Save case' }).click();
  await expect(page.locator('.saved-list li')).toHaveCount(1);
  await expect(cards.first().getByRole('button', { name: 'Relevant', exact: true })).toHaveAttribute('aria-pressed', 'false');
  await cards.first().getByRole('button', { name: 'Relevant', exact: true }).click();
  await cards.first().getByLabel('Optional feedback reason').fill('secured driver arrest offense');
  await cards.first().getByRole('button', { name: 'Save reason' }).click();
  await expect(cards.first().getByRole('button', { name: 'Save reason' })).toBeDisabled();
  await expect(page.locator('.saved-list li')).toHaveCount(1);
  await page.getByRole('button', { name: 'Search again →' }).click();
  await expect(page.getByLabel('Search round')).toContainText('Round 2');
  await page.locator('.trace summary').click();
  await expect(page.locator('.trace')).toContainText('secured driver arrest offense');
  const downloadPromise=page.waitForEvent('download');
  await page.getByRole('link', { name: /Export collection/ }).click();
  const download=await downloadPromise;
  await download.saveAs(testInfo.outputPath('selected-cases.csv'));
  expect(download.suggestedFilename()).toBe('selected-cases.csv');
  await page.reload();
  await expect(page.locator('.saved-list li')).toHaveCount(1);
  await expect(page.getByLabel('Search round')).toContainText('Round 2');
  await page.getByRole('button', { name: /Workspace settings/ }).click();
  await page.getByLabel('Appearance').selectOption('dark');
  await expect(page.locator('html')).toHaveAttribute('data-theme','dark');
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme','dark');
  await page.getByRole('button', { name: /Workspace settings/ }).click();
  await page.getByLabel('Appearance').selectOption('light');
  await page.getByRole('button', { name: 'Close', exact:true }).click();
  await page.screenshot({path:testInfo.outputPath('workspace-desktop.png'),fullPage:true});
  await page.setViewportSize({width:390,height:844});
  await expect(page.getByRole('button', { name: 'Search again →' })).toBeVisible();
  expect(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy();
  await page.screenshot({path:testInfo.outputPath('workspace-mobile.png'),fullPage:true});
});

test('structured evidence and legacy rounds remain readable; provider consent stays independent', async ({ page }) => {
  // Synthetic API responses exercise rendering and consent, not live provider behavior.
  const passage = { evidence_id:'e1',text:'The officers searched the car at the scene. They later obtained a warrant.',section_number:2,source_url:'https://example.test/opinion',opinion_scope:'lead opinion' };
  const structured = { id:'cl-synthetic',case_name:'Synthetic source-linked result',citation:'Synthetic fixture',court:'scotus',decision_date:'2020-01-01',source_url:passage.source_url,summary:'',explanation:'Source facts. Compare the sequence.',explanation_kind:'model_generated',passages:[passage],analysis_points:[
    {kind:'case_facts',text:'The search occurred at the scene before the warrant.',attribution:'court',evidence_ids:['e1']},
    {kind:'comparison',text:'Check how this sequence differs from the matter.',attribution:'analyst',evidence_ids:['e1']},
  ],source_reference_status:'checked',legal_support_status:'not_verified'};
  const legacy = {...structured,id:'cl-legacy',case_name:'Legacy saved result',explanation:'Earlier saved explanation remains available.',analysis_points:undefined,passages:[{...passage,evidence_id:undefined}]};
  const matter = {id:'synthetic',title:'Synthetic rendering check',source:'courtlistener',question:'Compare search sequence.',facts:'Synthetic public test facts.',court:'all',date_from:'1900-01-01',date_to:'2026-11-27'};
  const round = {id:'r1',number:1,query:'synthetic',status:'completed',stop_reason:'Fixture complete',actions:[],results:[structured,legacy],feedback_snapshot:{},created_at:'2026-11-27',mode:'openai_agent'};
  await page.route('**/api/bootstrap',route=>route.fulfill({json:{csrf_token:'synthetic-test-token',capabilities:{mode:'test',agent_available:true,corpus_count:0,courtlistener_available:true},settings:{theme:'light',font_size:'normal',density:'comfortable',preferred_summary:'concise'},matters:[matter]}}));
  await page.route('**/api/examples',route=>route.fulfill({json:[]}));
  await page.route('**/api/matters/synthetic',route=>route.fulfill({json:{matter,rounds:[round],feedback:{},selections:[]}}));
  await page.goto('/');
  const search = page.getByRole('button',{name:'Search again →'});
  await expect(search).toBeDisabled();
  await page.getByLabel('Allow search queries from this matter and feedback to be sent to CourtListener.').check();
  await expect(search).toBeDisabled();
  await expect(page.locator('#search-readiness')).toContainText('OpenAI');
  await page.getByLabel('Use AI assistance').uncheck();
  await expect(search).toBeEnabled();
  await page.getByLabel('Use AI assistance').check();
  await expect(search).toBeDisabled();
  await page.getByLabel('Allow this question, facts, feedback, and opinion passages to be sent to OpenAI. API charges apply.').check();
  await expect(search).toBeEnabled();
  const card = page.locator('.case-card').filter({hasText:'Synthetic source-linked result'});
  await expect(card.locator('.source-preview blockquote')).toHaveText(passage.text);
  await card.getByRole('button',{name:/Inspect evidence/}).click();
  await expect(page.locator('dialog')).toContainText('The search occurred at the scene before the warrant.');
  await expect(page.locator('dialog')).toContainText('AI attribution: court');
  await expect(page.locator('dialog')).toContainText('the explanation still needs legal review');
  await page.getByRole('button',{name:'View text section 2'}).first().click();
  await expect(page.locator('#source-passage-0')).toBeFocused();
  await page.getByRole('button',{name:'Close source inspection'}).click();
  await page.locator('.case-card').filter({hasText:'Legacy saved result'}).getByRole('button',{name:/Inspect evidence/}).click();
  await expect(page.locator('dialog')).toContainText('Earlier saved explanation remains available.');
  await expect(page.locator('dialog .analysis-points')).toHaveCount(0);
  await page.getByRole('button',{name:'Close source inspection'}).click();
});
