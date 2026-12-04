declare module 'virtual:course-catalog' {
  const catalog: Record<
    import('../lib/types').TrackId,
    import('./courseCatalog').CourseTrackCatalog
  >;
  export default catalog;
}
