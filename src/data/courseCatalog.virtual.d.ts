declare module 'virtual:course-catalog' {
  const catalog: Record<
    import('../lib/types').TrackId,
    import('./courseCatalog').CourseTrackCatalog
  >;
  export default catalog;
}

declare module 'virtual:course-lesson-loaders' {
  const loaders: Record<string, () => Promise<{ default: import('./courseLesson').CourseLesson }>>;
  export default loaders;
}

declare module 'virtual:course-quiz-loaders' {
  const loaders: Record<string, () => Promise<{ default: import('./types').Question[] }>>;
  export default loaders;
}
