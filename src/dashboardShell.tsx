import { renderToStaticMarkup } from 'react-dom/server';
import { createPath, Router } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';

export function renderDashboardShell(): string {
  const navigator = {
    createHref: (to: Parameters<typeof createPath>[0] | string) =>
      '#' + (typeof to === 'string' ? to : createPath(to)),
    go() {},
    push() {},
    replace() {},
  };
  return renderToStaticMarkup(
    <Router location="/" navigator={navigator} static>
      <Layout><Dashboard prerender /></Layout>
    </Router>,
  );
}
