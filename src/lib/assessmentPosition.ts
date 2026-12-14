import type { AssessmentForm, LearningAttempt } from './securityLearning';

// One small marker per form. No answers, grades or timer state.
const key = (form: AssessmentForm) => 'alertopolis-assessment-position-v1:' + form.id;
interface Marker { version: 1; attempt: string; revision: string; item: string }

function read(form: AssessmentForm): Marker | null {
    const raw = localStorage.getItem(key(form));
    if (raw === null) return null;
    const value = raw.length <= 1024 && JSON.parse(raw);
    if (value?.version !== 1 || typeof value.attempt !== 'string' ||
        typeof value.revision !== 'string' || typeof value.item !== 'string') {
        throw new Error('Invalid assessment position');
    }
    return value;
}

function current(form: AssessmentForm, attempt: LearningAttempt) {
    return attempt.formId === form.id && attempt.revision === form.revision &&
        attempt.finishedAt === undefined && Date.now() < attempt.deadline;
}

export function lastQuestion(form?: AssessmentForm, attempt?: LearningAttempt) {
    if (!form || !attempt || !current(form, attempt)) return 0;
    try {
        const marker = read(form);
        if (!marker || marker.attempt !== attempt.id || marker.revision !== form.revision) return 0;
        return Math.max(0, form.items.findIndex(item => item.id === marker.item));
    } catch {
        return 0;
    }
}

export function rememberQuestion(form: AssessmentForm, attempt: LearningAttempt, index: number) {
    if (!current(form, attempt) || !form.items[index]) return false;
    try {
        const previous = read(form);
        const item = form.items[index].id;
        if (previous?.attempt === attempt.id && previous.revision === form.revision && previous.item === item)
            return true;
        const marker: Marker = { version: 1, attempt: attempt.id, revision: form.revision, item };
        const raw = JSON.stringify(marker);
        if (raw.length > 1024) return false;
        localStorage.setItem(key(form), raw);
        return true;
    } catch {
        return false;
    }
}
