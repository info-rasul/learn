import { createContext, useContext, type ReactNode } from 'react';
import { courseHome, examHref, lessonHref, statsHref, type CourseId } from './course';

const CourseContext = createContext<CourseId>('murphy');

export function CourseProvider({ course, children }: { course: CourseId; children: ReactNode }) {
  return <CourseContext.Provider value={course}>{children}</CourseContext.Provider>;
}

export function useCourse(): CourseId {
  return useContext(CourseContext);
}

export function useCourseLinks() {
  const course = useCourse();
  return {
    course,
    home: courseHome(course),
    exam: examHref(course),
    stats: statsHref(course),
    lesson: (id: number, view?: string) => lessonHref(course, id, view),
  };
}
