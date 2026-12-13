import { Component, type ReactNode } from 'react';

// A stale or unreachable chunk should only affect the route that needs it.
export default class RouteLoadBoundary extends Component<{ children: ReactNode; page: string }, { failed: boolean }> {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  render() {
    if (!this.state.failed) return this.props.children;
    return <div role="alert" className="rounded-xl border border-amber-500/40 bg-amber-950/20 p-4 text-sm text-amber-100">
      <p className="mb-3">No se pudo abrir {this.props.page}. Puede que haya una versión nueva de la web o que se haya cortado la conexión.</p>
      <button
        type="button"
        className="min-h-11 rounded-lg border border-amber-500/60 px-3 py-2 font-semibold hover:bg-amber-950/60 focus-visible:outline-2 focus-visible:outline-amber-200"
        onClick={() => window.location.reload()}
      >
        Recargar la página
      </button>
    </div>;
  }
}
