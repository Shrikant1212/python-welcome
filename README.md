# python-welcome

Sample Python (Flask) welcome web app for Shrikant's local Kubernetes lab.

Full local CI/CD loop (local Gitea + local registry, mirrored to GitHub; no Docker Hub push):

1. Code + Helm chart live in local Gitea repo `labadmin/python-welcome`.
2. Tekton pipeline `python-welcome-build` (namespace `ci`) clones this repo,
   builds the image with Kaniko, pushes it to the local registry
   `registry.registry.svc.cluster.local:5000/python-welcome:<tag>`,
   then commits the new tag into `charts/python-welcome/values.yaml`.
3. Argo CD Application `python-welcome` watches the Helm chart in this repo
   and deploys it to namespace `python-welcome`.

## Change the welcome message

Edit `welcomeMessage` in `charts/python-welcome/values.yaml` (or the default
in `app/app.py`), commit to Gitea, and Argo CD rolls it out. For a code
change, commit and re-run the Tekton pipeline (see `~/k8s/README-lab.md`
on the Mac) — it builds a new image tag and updates values.yaml for you.

## Layout

- `app/app.py` — Flask app, `/` welcome page, `/healthz` probe endpoint
- `Dockerfile`, `requirements.txt`
- `charts/python-welcome/` — Helm chart Argo CD deploys
- `tekton/` — Tekton Tasks + Pipeline used for the build

## GitOps rules

- Git is the source of truth: change code/config here, not by hand on the cluster.
- Tekton builds and pushes images to the local registry; Argo CD deploys from git.
- Never commit credentials, passwords, tokens, or keys. Secrets live only in
  Kubernetes Secrets and are referenced by name (for example `secretKeyRef`).
- This GitHub repository mirrors the local Gitea lab repo of the same project.
