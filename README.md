# ATD North London Painters website

[Live site](https://atdnorthlondon.co.uk) · [Build and publish ATD](https://github.com/atd888/atd-website/actions/workflows/atd-pages.yml)

## Updating the site

1. Edit the source on a review branch. For a shared banner or the winter offer, start in `build_site.py`. Check related terms, the FAQ, `decorating_guide.py` and the offer checkbox in `docs/enquiry/booking.html` when eligibility changes.
2. Edit other page content in the relevant Python helpers and JSON data. Edit static files directly under `docs/`, including `style.css`, `app.js`, photos and enquiry files. Keep credentials and client records out of this public repository.
3. Open a pull request and check the build result before merging. The review build runs tests without deploying. A merge to main rebuilds every generated page and publishes only after the checks pass.
4. Check the deployment result and verify the live site. If a release needs undoing, revert its source changes through a reviewed pull request. To retry a deployment, run the workflow on main.

GitHub Pages uses GitHub Actions. Each clean build starts with the static files in `docs/` and runs `sh publish.sh` on a temporary runner. Generated marketing HTML in the repository is a historical copy and can differ from what is live. Editing that HTML alone will not change a generated page. Keep the source in GitHub and use the live URL to verify the result.

For local checks use a fresh checkout, run `sh publish.sh` and then `node --test source-attribution.test.cjs`. Commit the intended source and static inputs only. Keep Hello Honey resources separate.
