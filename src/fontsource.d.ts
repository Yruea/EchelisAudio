// Newer @fontsource packages export `./*` -> `./*.css` with no type entry,
// so extension-less side-effect imports like '@fontsource/barlow/latin-400'
// need a declaration for astro check.
declare module '@fontsource/*';
