import type { ComponentProps } from 'react';

type LinkProps = Omit<ComponentProps<'a'>, 'href'> & { to: string };
type NavLinkProps = Omit<LinkProps, 'className'> & {
  className?: string | ((state: { isActive: boolean }) => string);
  end?: boolean;
};

// The startup view only renders the dashboard. Its absolute hash links work
// natively until the application mounts its router.
export function Link({ to, ...props }: LinkProps) {
  return <a {...props} href={'#' + to} />;
}

export function NavLink({ to, className, end: _end, ...props }: NavLinkProps) {
  const isActive = to === '/';
  return (
    <Link
      {...props}
      to={to}
      aria-current={isActive ? 'page' : undefined}
      className={typeof className === 'function' ? className({ isActive }) : className}
    />
  );
}

export function useNavigate() {
  // Event handlers aren't serialized. The bootstrap handles early navigation.
  return () => {};
}

export function Skyline() {
  return <template data-startup-skyline />;
}
