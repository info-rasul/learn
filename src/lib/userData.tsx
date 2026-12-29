import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import type { Attempt, ExamResult, LessonResults, SavedAnalysis, UserSettings } from '../types';
import type { CourseId } from './course';
import { readJSON, userKey, writeJSON } from './storage';
import { isPassing, pushResult } from './scoring';

const HISTORY_LIMIT = 5000;

/** Murphy keys stay `murphy:*`, so existing progress survives. Polyglot 32 uses `p32:*`. */
export const courseKey = (email: string, course: CourseId, name: string) => userKey(email, `${course}:${name}`);

/** A word is learnt after this many correct picks, as the 0–3 circles in Polyglot. */
export const WORD_MASTERED = 3;

export type WordScores = Record<number, Record<string, number>>;

export const DEFAULT_SETTINGS: UserSettings = { mode: 'tiles', autoSpeak: true, speechRate: 0.9 };

interface UserDataValue {
  email: string;
  results: LessonResults;
  passed: number[];
  history: Attempt[];
  settings: UserSettings;
  analysis: SavedAnalysis | null;
  lastExam: ExamResult | null;
  wordScores: WordScores;
  recordAttempt: (attempt: Omit<Attempt, 'ts'>) => void;
  updateSettings: (patch: Partial<UserSettings>) => void;
  saveAnalysis: (analysis: SavedAnalysis) => void;
  saveExam: (exam: ExamResult) => void;
  setWordScore: (lessonId: number, word: string, score: number) => void;
  resetLesson: (lessonId: number) => void;
  resetAll: () => void;
}

const UserDataContext = createContext<UserDataValue | null>(null);

function resultsFromHistory(history: Attempt[]): LessonResults {
  const results: LessonResults = {};
  for (const a of history) {
    if (!a.exam) results[a.lessonId] = pushResult(results[a.lessonId], a.correct);
  }
  return results;
}

function loadResults(email: string, course: CourseId, history: Attempt[]): LessonResults {
  const stored = readJSON<LessonResults | null>(courseKey(email, course, 'results'), null);
  return stored ?? resultsFromHistory(history);
}

function loadPassed(email: string, course: CourseId, results: LessonResults): number[] {
  const stored = readJSON<number[] | null>(courseKey(email, course, 'passed'), null);
  return stored ?? Object.keys(results).map(Number).filter((id) => isPassing(results[id]));
}

/** All learning data lives in this browser only, namespaced by the signed-in email and the course. */
export function UserDataProvider({ email, course, children }: { email: string; course: CourseId; children: ReactNode }) {
  const [history, setHistory] = useState<Attempt[]>(() => readJSON(courseKey(email, course, 'history'), []));
  const [results, setResults] = useState<LessonResults>(() => loadResults(email, course, history));
  const [passed, setPassed] = useState<number[]>(() => loadPassed(email, course, results));
  const [settings, setSettings] = useState<UserSettings>(() => ({
    ...DEFAULT_SETTINGS,
    ...readJSON<Partial<UserSettings>>(userKey(email, 'settings'), {}),
  }));
  const [analysis, setAnalysis] = useState<SavedAnalysis | null>(() => readJSON(courseKey(email, course, 'analysis'), null));
  const [lastExam, setLastExam] = useState<ExamResult | null>(() => readJSON(courseKey(email, course, 'exam'), null));
  const [wordScores, setWordScores] = useState<WordScores>(() => readJSON(courseKey(email, course, 'words'), {}));

  useEffect(() => writeJSON(courseKey(email, course, 'history'), history), [email, course, history]);
  useEffect(() => writeJSON(courseKey(email, course, 'results'), results), [email, course, results]);
  useEffect(() => writeJSON(courseKey(email, course, 'passed'), passed), [email, course, passed]);
  useEffect(() => writeJSON(userKey(email, 'settings'), settings), [email, settings]);
  useEffect(() => writeJSON(courseKey(email, course, 'analysis'), analysis), [email, course, analysis]);
  useEffect(() => writeJSON(courseKey(email, course, 'exam'), lastExam), [email, course, lastExam]);
  useEffect(() => writeJSON(courseKey(email, course, 'words'), wordScores), [email, course, wordScores]);

  // A lesson stays passed even if its score later drops, so the next lesson never re-locks.
  useEffect(() => {
    const newlyPassed = Object.keys(results)
      .map(Number)
      .filter((id) => isPassing(results[id]) && !passed.includes(id));
    if (newlyPassed.length) setPassed((prev) => [...prev, ...newlyPassed.filter((id) => !prev.includes(id))]);
  }, [results, passed]);

  const recordAttempt = useCallback((attempt: Omit<Attempt, 'ts'>) => {
    setHistory((prev) => {
      const next = [...prev, { ...attempt, ts: Date.now() }];
      return next.length > HISTORY_LIMIT ? next.slice(-HISTORY_LIMIT) : next;
    });
    if (!attempt.exam) {
      setResults((prev) => ({ ...prev, [attempt.lessonId]: pushResult(prev[attempt.lessonId], attempt.correct) }));
    }
  }, []);

  const updateSettings = useCallback((patch: Partial<UserSettings>) => {
    setSettings((prev) => ({ ...prev, ...patch }));
  }, []);

  const setWordScore = useCallback((lessonId: number, word: string, score: number) => {
    const nextScore = Math.max(0, Math.min(WORD_MASTERED, score));
    setWordScores((prev) => ({
      ...prev,
      [lessonId]: { ...prev[lessonId], [word]: nextScore },
    }));
  }, []);

  const resetLesson = useCallback((lessonId: number) => {
    setResults((prev) => {
      const next = { ...prev };
      delete next[lessonId];
      return next;
    });
    setWordScores((prev) => {
      const next = { ...prev };
      delete next[lessonId];
      return next;
    });
  }, []);

  const resetAll = useCallback(() => {
    setHistory([]);
    setResults({});
    setPassed([]);
    setAnalysis(null);
    setLastExam(null);
    setWordScores({});
  }, []);

  const value = useMemo<UserDataValue>(
    () => ({
      email,
      results,
      passed,
      history,
      settings,
      analysis,
      lastExam,
      wordScores,
      recordAttempt,
      updateSettings,
      saveAnalysis: setAnalysis,
      saveExam: setLastExam,
      setWordScore,
      resetLesson,
      resetAll,
    }),
    [
      email,
      results,
      passed,
      history,
      settings,
      analysis,
      lastExam,
      wordScores,
      recordAttempt,
      updateSettings,
      setWordScore,
      resetLesson,
      resetAll,
    ],
  );

  return <UserDataContext.Provider value={value}>{children}</UserDataContext.Provider>;
}

export function useUserData(): UserDataValue {
  const ctx = useContext(UserDataContext);
  if (!ctx) throw new Error('useUserData must be used inside UserDataProvider');
  return ctx;
}
