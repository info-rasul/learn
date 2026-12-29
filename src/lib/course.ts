export type CourseId = 'murphy' | 'p32';

export const COURSES: Record<CourseId, { id: CourseId; title: string; short: string; home: string; blurb: string }> = {
  murphy: {
    id: 'murphy',
    title: 'Грамматика Мёрфи',
    short: 'Мёрфи',
    home: '/',
    blurb: '145 уроков по разделам English Grammar in Use.',
  },
  p32: {
    id: 'p32',
    title: 'Полиглот 32',
    short: 'Полиглот 32',
    home: '/p32',
    blurb: '16 уроков: Perfect, причастия и Passive. Слова из курса Мёрфи, 100 фраз по правилу и 50 без него.',
  },
};

const LAST_COURSE_KEY = 'p16:course';

export function rememberCourse(course: CourseId): void {
  try {
    localStorage.setItem(LAST_COURSE_KEY, course);
  } catch {
    /* private mode */
  }
}

export function lastCourse(): CourseId {
  try {
    return localStorage.getItem(LAST_COURSE_KEY) === 'p32' ? 'p32' : 'murphy';
  } catch {
    return 'murphy';
  }
}

/** Settings and the verb table are shared, so they keep the course the learner left. */
export function courseFromPath(pathname: string): CourseId {
  if (pathname === '/p32' || pathname.startsWith('/p32/')) return 'p32';
  if (pathname === '/' || pathname.startsWith('/lesson/') || pathname === '/exam' || pathname === '/stats') return 'murphy';
  return lastCourse();
}

export function courseHome(course: CourseId): string {
  return COURSES[course].home;
}

export function examHref(course: CourseId): string {
  return course === 'p32' ? '/p32/exam' : '/exam';
}

export function statsHref(course: CourseId): string {
  return course === 'p32' ? '/p32/stats' : '/stats';
}

export function lessonHref(course: CourseId, id: number, view?: string): string {
  const root = course === 'p32' ? `/p32/lesson/${id}` : `/lesson/${id}`;
  return view ? `${root}/${view}` : root;
}
