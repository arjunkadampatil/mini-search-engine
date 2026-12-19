import { useEffect } from 'react';
import { Link, Route, Routes, useLocation, useSearchParams } from 'react-router';
import Layout from './components/Layout';
import About from './pages/About';
import Doc from './pages/Doc';
import Home from './pages/Home';
import Search from './pages/Search';
import Stats from './pages/Stats';

const TITLES: Record<string, string> = { '/': 'Mini Search', '/stats': 'Index statistics', '/about': 'How it works' };

function NotFound() {
  return (
    <div className="card mx-auto max-w-lg text-center">
      <h1 className="text-2xl font-bold">Page not found</h1>
      <Link to="/" className="btn btn-primary mt-4">
        Back to search
      </Link>
    </div>
  );
}

export default function App() {
  const { pathname } = useLocation();
  const [params] = useSearchParams();
  const q = params.get('q');
  useEffect(() => {
    const title = pathname === '/search' && q ? q : pathname.startsWith('/doc/') ? 'Document' : (TITLES[pathname] ?? 'Not found');
    document.title = title === 'Mini Search' ? 'Mini Search · Search computer-science Wikipedia' : `${title} · Mini Search`;
  }, [pathname, q]);
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/search" element={<Search />} />
        <Route path="/doc/:id" element={<Doc />} />
        <Route path="/stats" element={<Stats />} />
        <Route path="/about" element={<About />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </Layout>
  );
}
