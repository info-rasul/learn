import { useEffect } from 'react';
import { HashRouter, Navigate, Route, Routes, useLocation } from 'react-router-dom';
import { AuthProvider, useAuth } from './lib/auth';
import { courseFromPath, rememberCourse } from './lib/course';
import { CourseProvider } from './lib/courseContext';
import { UserDataProvider } from './lib/userData';
import Layout from './components/Layout';
import LoginPage from './pages/LoginPage';
import HomePage from './pages/HomePage';
import LessonPage from './pages/LessonPage';
import VerbTablePage from './pages/VerbTablePage';
import StatsPage from './pages/StatsPage';
import ExamPage from './pages/ExamPage';
import SettingsPage from './pages/SettingsPage';

// HashRouter: GitHub Pages has no server-side rewrites, so deep links must live after "#".
export default function App() {
  return (
    <HashRouter>
      <AuthProvider>
        <Shell />
      </AuthProvider>
    </HashRouter>
  );
}

function Shell() {
  const { user } = useAuth();
  const { pathname } = useLocation();
  const course = courseFromPath(pathname);
  useEffect(() => {
    if (pathname === '/p32' || pathname.startsWith('/p32/') || pathname === '/' || pathname.startsWith('/lesson/') || pathname === '/exam' || pathname === '/stats') {
      rememberCourse(course);
    }
  }, [course, pathname]);
  if (!user) return <LoginPage />;

  return (
    <CourseProvider course={course}>
      <UserDataProvider key={`${user.email}:${course}`} email={user.email} course={course}>
        <Layout>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/p32" element={<HomePage />} />
            <Route path="/lesson/:id" element={<LessonPage />} />
            <Route path="/lesson/:id/theory" element={<LessonPage view="theory" />} />
            <Route path="/lesson/:id/practice" element={<LessonPage view="practice" />} />
            <Route path="/lesson/:id/ask" element={<LessonPage view="ask" />} />
            <Route path="/lesson/:id/words" element={<LessonPage view="words" />} />
            <Route path="/p32/lesson/:id" element={<LessonPage />} />
            <Route path="/p32/lesson/:id/theory" element={<LessonPage view="theory" />} />
            <Route path="/p32/lesson/:id/practice" element={<LessonPage view="practice" />} />
            <Route path="/p32/lesson/:id/ask" element={<LessonPage view="ask" />} />
            <Route path="/p32/lesson/:id/words" element={<LessonPage view="words" />} />
            <Route path="/table" element={<VerbTablePage />} />
            <Route path="/exam" element={<ExamPage />} />
            <Route path="/p32/exam" element={<ExamPage />} />
            <Route path="/stats" element={<StatsPage />} />
            <Route path="/p32/stats" element={<StatsPage />} />
            <Route path="/settings" element={<SettingsPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </Layout>
      </UserDataProvider>
    </CourseProvider>
  );
}
