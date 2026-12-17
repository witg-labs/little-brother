# Pack: WordPress

For running a WordPress site with an AI agent doing the edits. WordPress is where "the tool said it worked" goes to die: builders, caches, and hosted-plan limits all sit between a change and what a visitor actually sees. These rules exist because each one was learned from a change that reported success and was not.

## Standards

- **Verify the served page, never the editor.** After any content or builder-data write, load the public page and check what actually rendered. For rich content, check at character level: real characters present in the counts expected, no literal escape sequences or markup fragments visible as text. An editor preview, a success message, or a screenshot of the admin is not verification.
- **Purge caches in the same pass as the write.** Page cache, builder element cache, and asset caches all hold the old version. A fix that does not purge them has not shipped, whatever the editor shows.
- **The child theme is the source of truth for styling.** CSS and typography live in the child theme (or the customizer's versioned equivalent), never as scattered inline edits or parent-theme changes that the next update erases. If a change is worth making, it is worth making where it survives.
- **Back up before structural changes.** Theme edits, plugin installs, and bulk content operations start with a restorable backup, named and dated. "Undo" is not a backup strategy.
- **Know the plan's real limits before promising a format.** Hosted tiers restrict uploads, media processing, plugins, and code access in ways the marketing page soft-pedals. Check the actual limit (file types, video handling, storage) before building content that depends on it, and route around it early (embed rather than upload, compress rather than assume).
- **Plugin discipline.** Every plugin is a maintenance and security liability: install for a named need, record why in the site file, remove what is unused. An agent never installs a plugin on its own initiative.
- **Publishing gate.** Every post passes the same pre-publish check: title, slug, featured image set, internal links correct, one consistent format, and discoverability basics in place (description, headings that say what the post is, the site's AI/SEO files current). The gate is a list, run every time, not a vibe.
- **One format, kept.** The site has a post format: learn it from the existing posts, write it down in the site file, and hold every new post to it. Format drift is how a site starts looking abandoned.

## Setup questions (asked at install, one at a time)

1. Which site, hosted where, on what plan, and who else can publish to it?
2. What is the site's post format and its styling source of truth (child theme, customizer, page builder)?
3. What has already bitten you on this site: the failure the agent must never repeat?

## What this pack does not do

It does not choose hosting, write the content's opinions, or touch DNS, payments, or account recovery without the site owner's explicit go-ahead on the exact change.
