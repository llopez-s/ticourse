import { modulesOf } from './courseProgress';
import quizLoaders from 'virtual:course-quiz-loaders';

// A boss uses the same authored questions, ordered by module, as lesson quizzes.
// Reuse those chunks (including ones the learner has already cached) instead of
// sending the entire curriculum or creating a duplicate section bank.
export async function loadBossQuestions(sectionId: string) {
  const quizzes = modulesOf(sectionId).filter((mod) => mod.hasQuiz);
  const banks = await Promise.all(quizzes.map(async ({ id }) => (await quizLoaders[id]()).default));
  return banks.flat();
}
