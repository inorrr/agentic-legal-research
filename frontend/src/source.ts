import type { CaseResult, Passage, ResearchSource } from './types';

export function canSearch(options: {
  source: ResearchSource; corpusCount: number; courtlistenerAvailable: boolean;
  consentSource: boolean; useModel: boolean; agentAvailable: boolean; consentModel: boolean;
}) {
  const sourceReady = options.source === 'courtlistener'
    ? options.courtlistenerAvailable && options.consentSource
    : options.corpusCount > 0;
  return sourceReady && (!options.useModel || options.agentAvailable && options.consentModel);
}

export function passageLocation(passage: Passage) {
  // Links come from the stored source snapshot. Section numbers are app locators,
  // never PDF pages, reporter pinpoints, or invented URL fragments.
  return {
    url: passage.source_url,
    label: passage.pdf_page !== undefined ? `PDF page ${passage.pdf_page}`
      : passage.locator_label || (passage.section_number !== undefined ? `Text section ${passage.section_number}` : 'Source passage'),
  };
}

export function isCourtListenerCase(item: CaseResult) {
  return item.retrieval_mode?.startsWith('courtlistener') || item.id.startsWith('cl-')
    || item.passages.some(passage => passage.section_number !== undefined);
}

export function sourcePreview(item: CaseResult, limit = 220) {
  const passage = item.passages.find(entry => entry.text.trim());
  if (!passage) return null;
  const original = passage.text.trim();
  const clipped = original.slice(0, limit);
  const wordEnd = clipped.lastIndexOf(' ');
  // Use only an exact source substring, never a generated synopsis or metadata.
  const text = original.length > limit && wordEnd > limit / 2 ? clipped.slice(0, wordEnd).trimEnd() : clipped;
  return { text, truncated: text.length < original.length, location: passageLocation(passage).label };
}

export function searchReadinessHint(options: Parameters<typeof canSearch>[0]) {
  if (options.source === 'courtlistener') {
    if (!options.courtlistenerAvailable) return 'CourtListener is not configured. Complete local token setup and restart the app.';
    if (!options.consentSource) return 'Allow CourtListener access to enable search.';
  } else if (!options.corpusCount) return 'Import the local opinions to enable search.';
  if (options.useModel && !options.agentAvailable) return 'AI access is unavailable. Turn off AI assistance to use keyword search.';
  if (options.useModel && !options.consentModel) return 'Allow OpenAI access, or turn off AI assistance.';
  return '';
}
