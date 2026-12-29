import type { LessonWord } from '../types';
import { WORD_MASTERED } from './userData';

export function wordScore(scores: Record<string, number> | undefined, word: string): number {
  return Math.min(WORD_MASTERED, scores?.[word] ?? 0);
}

/** Share of the lesson vocabulary already scored, 0–100. */
export function wordsPercent(words: LessonWord[] | undefined, scores: Record<string, number> | undefined): number {
  if (!words?.length) return 0;
  const sum = words.reduce((total, word) => total + wordScore(scores, word.en), 0);
  return Math.round((sum / (words.length * WORD_MASTERED)) * 100);
}

export function wordGroup(word: LessonWord): string {
  if (word.forms) return 'Глаголы';
  if (word.en.includes(' ')) return 'Выражения';
  return 'Слова';
}
