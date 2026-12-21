import { definePlugin, defineRule, type ESTree } from '@oxlint/plugins';

type Location =
  | { layer: 'route' }
  | { layer: 'feature'; feature: string }
  | { layer: 'ui' }
  | { layer: 'components' }
  | { layer: 'shared' }
  | { layer: 'entry' };

const APP_SOURCE = /\/apps\/[^/]+\/src\/(.+)$/;
const ALIAS = /^@\/(.+)$/;
const ROUTE_ROOTS = new Set(['app', 'routes']);

function locate(pathInSrc: string): Location {
  const [root = '', second] = pathInSrc.split('/');
  if (second === undefined) return { layer: 'entry' };
  if (ROUTE_ROOTS.has(root)) return { layer: 'route' };
  if (root === 'features') return { layer: 'feature', feature: second };
  if (root === 'components') return second === 'ui' ? { layer: 'ui' } : { layer: 'components' };
  return { layer: 'shared' };
}

function violation(importer: Location, target: Location): string | undefined {
  if (target.layer === 'route') {
    return 'Nothing imports route files. Move the shared code into features/, components/ or lib/.';
  }
  if (target.layer === 'feature') {
    if (importer.layer === 'feature' && importer.feature !== target.feature) {
      return `Feature "${importer.feature}" may not import feature "${target.feature}". Promote the shared code to components/ or lib/.`;
    }
    if (importer.layer === 'ui' || importer.layer === 'components' || importer.layer === 'shared') {
      return 'Shared code may not import a feature. Features build on components/, hooks/ and lib/, never the other way.';
    }
  }
  if (importer.layer === 'ui' && target.layer === 'components') {
    return 'UI primitives may only import other primitives, hooks/ and lib/, not app components.';
  }
  if (importer.layer === 'route' && target.layer === 'ui') {
    return 'Route files render one screen or page from features/. Move the UI into features/<name>/.';
  }
  return undefined;
}

const layers = defineRule({
  meta: {
    type: 'problem',
    docs: { description: 'Enforce the route → feature → components → ui layering inside each app' },
  },
  create(context) {
    const importerPath = APP_SOURCE.exec(context.filename)?.[1];
    if (!importerPath) return {};
    const importer = locate(importerPath);

    const check = (source: ESTree.Node | null | undefined) => {
      if (!source || source.type !== 'Literal' || typeof source.value !== 'string') return;
      const targetPath = ALIAS.exec(source.value)?.[1];
      if (!targetPath) return;
      const message = violation(importer, locate(targetPath));
      if (message) context.report({ node: source, message });
    };

    return {
      ImportDeclaration: node => check(node.source),
      ExportNamedDeclaration: node => check(node.source),
      ExportAllDeclaration: node => check(node.source),
      ImportExpression: node => check(node.source),
    };
  },
});

export default definePlugin({
  meta: { name: 'boundaries' },
  rules: { layers },
});
