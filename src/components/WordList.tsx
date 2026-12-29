import { useEffect, useRef, useState } from 'react';
import type { LessonWord } from '../types';
import { speak, speakAll, speechSupported } from '../lib/speech';
import { useUserData } from '../lib/userData';
import { wordGroup, wordScore } from '../lib/wordProgress';

const spoken = (w: LessonWord) => (w.forms ? `${w.en}, ${w.forms}` : w.en);

/** «1 слово», «3 слова», «12 слов». */
export function wordsCount(n: number): string {
  const tens = n % 100;
  const ones = n % 10;
  const form = tens >= 11 && tens <= 14 ? 'слов' : ones === 1 ? 'слово' : ones >= 2 && ones <= 4 ? 'слова' : 'слов';
  return `${n} ${form}`;
}

interface Props {
  words: LessonWord[];
  /** Per-word score 0–3, as in the Polyglot word list. */
  scores?: Record<string, number>;
  grouped?: boolean;
}

/** The lesson's new words: tap a word to hear it. */
export default function WordList({ words, scores, grouped = false }: Props) {
  const { settings } = useUserData();
  const [playing, setPlaying] = useState(-1);
  const stop = useRef<(() => void) | null>(null);

  useEffect(() => () => stop.current?.(), []);

  function tap(i: number) {
    stop.current?.();
    stop.current = null;
    speak(spoken(words[i]), settings.speechRate);
  }

  function toggleAll() {
    if (playing >= 0) {
      stop.current?.();
      stop.current = null;
      return;
    }
    stop.current = speakAll(words.map(spoken), settings.speechRate, setPlaying);
  }

  const groups = grouped
    ? ['Глаголы', 'Выражения', 'Слова']
        .map((name) => ({ name, items: words.map((word, index) => ({ word, index })).filter((row) => wordGroup(row.word) === name) }))
        .filter((group) => group.items.length)
    : [{ name: '', items: words.map((word, index) => ({ word, index })) }];

  return (
    <div className="words">
      <div className="words-tools">
        {speechSupported && (
          <button type="button" className="btn small" onClick={toggleAll}>
            {playing >= 0 ? 'Остановить' : 'Прослушать все'}
          </button>
        )}
      </div>
      {groups.map((group) => (
        <section key={group.name || 'all'}>
          {group.name && <h2 className="word-group">{group.name}</h2>}
          <ul className="word-list">
            {group.items.map(({ word, index }) => {
              const score = scores ? wordScore(scores, word.en) : null;
              return (
                <li key={word.en}>
                  <button type="button" className={playing === index ? 'word-row playing' : 'word-row'} onClick={() => tap(index)}>
                    {score !== null && (
                      <span className={score >= 3 ? 'word-score done' : score > 0 ? 'word-score mid' : 'word-score'} aria-label={`Балл ${score}`}>
                        {score || ''}
                      </span>
                    )}
                    <span className="word-en">
                      <b>{word.en}</b>
                      {word.forms && <span className="word-forms"> · {word.forms.replace(/,\s*/g, ' · ')}</span>}
                    </span>
                    <span className="word-ru">{word.ru}</span>
                    {speechSupported && (
                      <svg className="word-speaker" viewBox="0 0 24 24" aria-hidden="true">
                        <path d="M11 5 6 9H2v6h4l5 4V5z" />
                        <path d="M15.5 8.5a5 5 0 0 1 0 7" />
                      </svg>
                    )}
                  </button>
                </li>
              );
            })}
          </ul>
        </section>
      ))}
    </div>
  );
}
