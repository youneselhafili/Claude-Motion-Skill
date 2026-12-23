# Contributing to Claude Motion Skill

<div dir="rtl">

**ملخص بالعربية:** افتح بلاغًا قبل التغييرات الكبيرة، واعمل على فرع مستقل، واجعل كل طلب دمج لموضوع واحد. عند تعديل README حدّث العربية والإنجليزية معًا. لا ترفع ملفات لا تملك حق نشرها، ولا تعرض رسمًا توضيحيًا على أنه نتيجة حقيقية. المشروع منشور برخصة MIT، وبإرسال مساهمتك توافق على نشرها بالرخصة نفسها.

</div>

## Before you start

- For a typo or a broken link, open a pull request directly.
- For a change to the skill's behaviour, [open an issue](https://github.com/youneselhafili/Claude-Motion-Skill/issues) first and describe the problem it solves.
- The project uses the [MIT License](LICENSE). By submitting a contribution, you agree to license it under the same terms.

## Report a problem

Include the stage where it happened, your operating system, how you installed the skill, the prompt you used, and the relevant part of `REPORT.md` or the error. Remove private information. Do not upload a reference video that you have no right to share.

## Make a change

1. Fork the repository and clone your fork.
2. Create a branch: `git switch -c docs/short-description`.
3. Make one focused change.
4. Check it against the list below.
5. Open a pull request against `main`. Say what changed, why, and how you tested it.

## Rules for the skill file

`Claude-motion-skill.md` is the source of truth. The documentation describes it.

- Keep the identifier `motion-from-reference`.
- Keep all seven stages and both approval gates unless an issue has agreed otherwise.
- Test behaviour changes on a real project and describe the result.
- When a rule or number changes, update the README, the guides and the affected SVG files.
- Update the `version` field and [CHANGELOG.md](CHANGELOG.md).

## Rules for documentation

- Update the English and Arabic parts of the README together.
- Wrap Arabic blocks in `<div dir="rtl">` and leave a blank line after the opening tag. Keep code blocks outside.
- Label illustrations clearly. Only call something a demo if the skill produced it.
- Do not add benchmarks, badges or features that cannot be verified.
- Store images in `docs/images/`, use relative paths and write alternative text.

## Publish a release

For maintainers. The release version is always the skill's `version` field, using [semantic versioning](https://semver.org/).

1. In a pull request, update `version` in `Claude-motion-skill.md`, move the changelog entries under the new version, and add `.github/release-notes/vX.Y.Z.md`.
2. Merge it into `main`.
3. Tag that commit and push the tag:

   ```bash
   git switch main && git pull
   git tag vX.Y.Z
   git push origin vX.Y.Z
   ```

The `Skill package` workflow then builds and checks the ZIP and publishes the release. It stops if the tag does not match the skill's version. The ZIP keeps the same filename in every release, so the "latest" download link never changes.

## Checklist

- [ ] Links and images work on GitHub.
- [ ] Mermaid diagrams render on GitHub.
- [ ] Commands were run, or marked as untested.
- [ ] Arabic text reads naturally from right to left.
- [ ] Every new asset may legally be published.
