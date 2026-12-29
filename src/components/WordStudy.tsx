import { useEffect, useMemo, useRef, useState } from 'react';
import { Link } from 'react-router-dom';
import type { Lesson, LessonWord } from '../types';
import { useCourseLinks } from '../lib/courseContext';
import { shuffle } from '../lib/tiles';
import { speak } from '../lib/speech';
import { useUserData, WORD_MASTERED } from '../lib/userData';
import { wordScore, wordsPercent } from '../lib/wordProgress';
import WordList from './WordList';

const OPTIONS = 6;

type Tab = 'train' | 'list';
type Mark = 'idle' | 'right' | 'wrong';

function optionsFor(words: LessonWord[], target: LessonWord): string[] {
  const others = shuffle(words.filter((word) => word.en !== target.en).map((word) => word.en));
  return shuffle([target.en, ...others.slice(0, OPTIONS - 1)]);
}

const EMPTY_WORD: LessonWord = { en: '', ru: '' };

function nextWord(words: LessonWord[], scores: Record<string, number> | undefined, avoid?: string): LessonWord {
  if (!words.length) return EMPTY_WORD;
  const open = words.filter((word) => wordScore(scores, word.en) < WORD_MASTERED);
  const pool = open.length ? open : words;
  const fresh = avoid ? pool.filter((word) => word.en !== avoid) : pool;
  const list = fresh.length ? fresh : pool;
  const lowest = Math.min(...list.map((word) => wordScore(scores, word.en)));
  const weak = list.filter((word) => wordScore(scores, word.en) === lowest);
  return weak[Math.floor(Math.random() * weak.length)];
}

/** Polyglot «Новые слова»: Russian prompt, six English choices, then the scored word list. */
export default function WordStudy({ lesson }: { lesson: Lesson }) {
  const links = useCourseLinks();
  const { settings, wordScores, setWordScore } = useUserData();
  const words = lesson.words ?? [];
  const scores = wordScores[lesson.id];
  const [tab, setTab] = useState<Tab>('train');
  const [current, setCurrent] = useState(() => nextWord(words, scores));
  const [choices, setChoices] = useState(() => optionsFor(words, current));
  const [mark, setMark] = useState<Mark>('idle');
  const [picked, setPicked] = useState<string | null>(null);
  const timer = useRef<number>(0);

  const percent = wordsPercent(words, scores);
  const score = wordScore(scores, current.en);

  const checks = useMemo(() => [0, 1, 2].map((i) => i < score), [score]);

  useEffect(() => {
    document.body.classList.add('task-open');
    return () => {
      document.body.classList.remove('task-open');
      window.clearTimeout(timer.current);
    };
  }, []);

  function show(word: LessonWord) {
    setCurrent(word);
    setChoices(optionsFor(words, word));
    setMark('idle');
    setPicked(null);
  }

  function choose(en: string) {
    if (mark !== 'idle') return;
    const ok = en === current.en;
    setPicked(en);
    setMark(ok ? 'right' : 'wrong');
    const nextScore = ok ? score + 1 : Math.max(0, score - 1);
    setWordScore(lesson.id, current.en, nextScore);
    if (settings.autoSpeak) speak(ok ? current.en : current.en, settings.speechRate);
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => {
      const updated = { ...scores, [current.en]: nextScore };
      show(nextWord(words, updated, ok ? current.en : undefined));
    }, ok ? 700 : 1400);
  }

  if (!words.length) {
    return (
      <div className="lesson">
        <Link to={links.lesson(lesson.id)} className="back-link">
          ← Урок {lesson.id}
        </Link>
        <h1>Новые слова</h1>
        <p className="muted">В этом уроке нет новых слов.</p>
      </div>
    );
  }

  return (
    <div className="word-study">
      <header className="word-study-bar">
        <Link className="task-back" to={links.lesson(lesson.id)}>
          ← Новые слова
        </Link>
      </header>

      {tab === 'train' ? (
        <div className="word-study-train">
          <div className="word-checks" aria-label={`Выучено шагов: ${score} из 3`}>
            {checks.map((on, i) => (
              <span key={i} className={on ? 'word-check on' : 'word-check'}>
                {on ? '✓' : ''}
              </span>
            ))}
          </div>
          <div className="word-prompt">{current.ru}</div>
          <div className="word-choice-grid">
            {choices.map((en) => {
              const state =
                mark === 'idle'
                  ? ''
                  : en === current.en
                    ? 'right'
                    : en === picked
                      ? 'wrong'
                      : '';
              return (
                <button type="button" key={en} className={`word-choice ${state}`} onClick={() => choose(en)} disabled={mark !== 'idle'}>
                  {en}
                </button>
              );
            })}
          </div>
          <div className="word-progress">
            <div className="word-progress-fill" style={{ width: `${percent}%` }} />
            <span>{percent} %</span>
          </div>
        </div>
      ) : (
        <div className="word-study-list">
          <WordList words={words} scores={scores} grouped />
        </div>
      )}

      <nav className="word-study-tabs">
        <button type="button" className={tab === 'train' ? 'active' : ''} onClick={() => setTab('train')}>
          Тренировка
        </button>
        <button type="button" className={tab === 'list' ? 'active' : ''} onClick={() => setTab('list')}>
          Список слов
        </button>
      </nav>
    </div>
  );
}
