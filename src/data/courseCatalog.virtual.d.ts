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

declare module 'virtual:course-exam-loaders' {
  const loaders: Record<'gcti' | 'opo', () => Promise<{ default: import('../data/examSample').ExamScope }>>;
  export default loaders;
}

declare module 'virtual:course-search-loaders' {
  const loaders: Record<import('../lib/types').TrackId, () => Promise<{ default: import('../lib/courseSearch').SearchData }>>;
  export default loaders;
}
