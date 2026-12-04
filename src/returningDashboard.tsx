import { renderToStaticMarkup } from 'react-dom/server';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import { withStartupProfile } from './startupProfile';

export function renderReturningDashboard(raw: string): string | undefined {
  return withStartupProfile(raw, () => renderToStaticMarkup(<Layout><Dashboard /></Layout>));
}
