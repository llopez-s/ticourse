import type { SupuestoMeta } from '../lib/supuesto';
import type { Module, PlacementBlock } from '../lib/types';
import type { LabMeta } from './labs';
import type { TrackMeta } from './tracks';

export type CatalogModule = Pick<Module, 'id' | 'sectionId' | 'title' | 'minutes'> & {
  hasQuiz: boolean;
};

export type CatalogLab = Pick<LabMeta, 'id' | 'sectionId' | 'title' | 'icon' | 'minutes' | 'xp'> & {
  mission?: { n: number };
};

type CatalogSupuesto = Pick<SupuestoMeta, 'id' | 'sectionIds' | 'title' | 'minutes' | 'integrator'>;

export type CourseTrackCatalog = Pick<
  TrackMeta,
  'id' | 'name' | 'icon' | 'tagline' | 'disclaimer' | 'campaign' | 'ranks' | 'sections'
> & {
  modules: CatalogModule[];
  labs: CatalogLab[];
  placement: Pick<PlacementBlock, 'id' | 'sectionId'>[];
  flashcardIds: string[];
  supuestos: CatalogSupuesto[];
  exam: Pick<TrackMeta['exam'], 'passPct' | 'sprint'>;
};

export { default as COURSE_CATALOG } from 'virtual:course-catalog';
