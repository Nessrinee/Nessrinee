"""All content for the profile. Edit this file, then run:  python3 profile_builder/build.py

Sources (nothing here is invented):
  - github.com/Nessrinee profile README and bio
  - Nessrinee/ShipKit-red README
  - merged PR titles / descriptions in Nessrinee/ShipKit_AWS
"""
USERNAME = "Nessrinee"
ASSET_DIR = "assets/redesign"          # new folder, so existing assets are never overwritten
OUTPUT_BRANCH = "output"               # generated activity files are published here

# TODO: put your real email here. Leave empty and the email icon is simply left out.
EMAIL = "nesrine.marouani22@hotmail.com"

LINKEDIN = "https://www.linkedin.com/in/nesrine-marouani-547651143"
PORTFOLIO = "https://devops-portfolio-devops.vercel.app/"
GITHUB = "https://github.com/Nessrinee"

HERO = {
    "status": "OPEN TO RELOCATION & VISA SPONSORSHIP",
    "name": "Nesrine Marouani",
    "role": "Cloud DevOps & Platform Engineer",
    "line": "Tunisia  ·  5 years building cloud-native platforms",
    "tag": "Kubernetes · AWS · Terraform · GitOps",
}

TYPING = [
    "Cloud DevOps & Platform Engineer",
    "Kubernetes · AWS · Terraform · GitOps",
    "CI/CD with a protected production gate",
    "Open to relocation and visa sponsorship",
]

ABOUT_INTRO = ("Cloud DevOps & Platform Engineer based in **Tunisia**. I design, automate and operate production "
               "infrastructure with a focus on **Kubernetes**, **AWS**, **Terraform** and **GitOps**. "
               "Five years building cloud-native platforms that are reliable, scalable and secure.")

ABOUT = [
    ("LATEST WORK", "ShipKit on AWS EKS",
     "Taking ShipKit v2 to Kubernetes on AWS: Terraform bootstrap, a managed node group, cluster addons with IRSA, a Helm chart, and a gated CI/CD pipeline that pushes images to ECR."),
    ("PLATFORM FOCUS", "Kubernetes, AWS, Terraform, GitOps",
     "Infrastructure as code, GitOps delivery and CI/CD pipelines, with Prometheus, Grafana and Loki for observability."),
    ("I CARE ABOUT", "Safe, repeatable delivery",
     "Production deploys behind manual approval, immutable image tags, network policies between services, secrets kept in AWS Parameter Store, and CVEs fixed fast."),
    ("OPEN TO", "Relocation and global projects",
     "Open to relocation, visa sponsorship, international mobility and global project opportunities. LinkedIn is the fastest way to reach me."),
]

# (category, [(label, icon)])  icon = key in icons.json, "aws" = custom cloud glyph, None = dot
SKILLS = [
    ("Cloud Platforms", [("AWS", "aws"), ("Amazon EKS", "aws"), ("Amazon ECR", "aws"), ("S3", "aws"), ("IAM", "aws"), ("SSM", "aws"), ("Parameter Store", "aws")]),
    ("Containers & Orchestration", [("Docker", "docker"), ("Kubernetes", "kubernetes"), ("Helm", "helm"), ("RBAC", None)]),
    ("CI/CD & Automation", [("GitHub Actions", "githubactions"),  ("ArgoCD", "argo")]),
    ("Infrastructure as Code", [("Terraform", "terraform"), ("Ansible", "ansible")]),
    ("Monitoring & Observability", [("Prometheus", "prometheus"), ("Grafana", "grafana")]),
    ("Programming & Scripting", [("Python", "python"), ("Bash", "gnubash"), ("Node.js", "nodedotjs")]),
    ("Operating Systems & Networking", [("Linux", "linux"), ("Nginx", "nginx"), ("Ingress", None), ("NetworkPolicy", None)]),
]

FLAGSHIP = {
    "name": "ShipKit_AWS",
    "eyebrow": "FLAGSHIP PROJECT  ·  CI/CD & AWS",
    "tagline": "Gated CI/CD from pull request to Amazon EKS",
    "desc": ("A production-hardened ShipKit v2 on Kubernetes in AWS. GitHub Actions separates CI on pull requests from a protected "
             "CD workflow on main, pushes immutable images to ECR, backs up the database to S3 before each deploy, and ships to EKS."),
    "chips": [("GitHub Actions", "githubactions"), ("Amazon ECR", "aws"), ("Amazon EKS", "aws"), ("Terraform", "terraform"), ("Helm", "helm"), ("Docker", "docker")],
    "repo": "https://github.com/Nessrinee/ShipKit_AWS",
    "repo_label": "github.com/Nessrinee/ShipKit_AWS",
    # Terminal lines and pipeline stages come from merged PRs. The ORDER of the stages is not read from the
    # workflow YAML: compare with .github/workflows in ShipKit_AWS and reorder here if needed.
    "terminal": [
        ("# ShipKit_AWS · delivery pipeline", "c"),
        ("ci      feat/* branches run checks only, never CD", "t"),
        ("cd      main only, 'production' environment", "t"),
        ("review  manual approval required", "t"),
        ("images  frontend + backend  ->  ECR", "t"),
        ("tag     {SHORT_SHA}-{RUN_NUMBER}  (immutable)", "t"),
        ("backup  database  ->  S3, before deploy", "t"),
        ("deploy  Amazon EKS", "g"),
    ],
    "stages": [("Pull request", "CI checks"), ("Merge to main", "CD starts"), ("Production", "manual review"),
               ("Build & push", "images to ECR"), ("Backup", "database to S3"), ("Deploy", "Amazon EKS")],
}

RELATED = {"label": "ShipKit", "note": "the original platform on a Linux VPS", "url": "https://github.com/Nessrinee/ShipKit-red"}

CARDS = [
    {"slug": "shipkit", "name": "ShipKit", "url": "https://github.com/Nessrinee/ShipKit-red",
     "desc": "Production-grade digital product platform with JWT auth, HMAC-signed license keys and a penetration-tested REST API. GitHub Actions runs lint, security scan, Docker build and VPS deploy.",
     "chips": [("Node.js", "nodedotjs"), ("Docker", "docker"), ("GitHub Actions", "githubactions"), ("JWT", "jsonwebtokens")]},
    {"slug": "eks", "name": "EKS with Terraform", "url": "https://github.com/Nessrinee/ShipKit_AWS",
     "desc": "Terraform bootstrap, a managed node group with IAM role and scaling, and cluster addons for networking, DNS, metrics and EBS storage using IRSA.",
     "chips": [("Terraform", "terraform"), ("Amazon EKS", "aws"), ("IAM", "aws")]},
    {"slug": "helm", "name": "Helm platform", "url": "https://github.com/Nessrinee/ShipKit_AWS",
     "desc": "Helm chart with HPA autoscaling, NetworkPolicies isolating frontend and backend, ExternalSecrets from AWS Parameter Store and a gp2-csi volume for the SQLite data.",
     "chips": [("Helm", "helm"), ("Kubernetes", "kubernetes"), ("Parameter Store", "aws")]},
    {"slug": "security", "name": "Security hardening", "url": "https://github.com/Nessrinee/ShipKit_AWS",
     "desc": "Audit fixes in ShipKit v2: constant-time login against email enumeration, a length guard for timingSafeEqual, dependency CVE upgrades, and tests for license keys, auth and webhooks.",
     "chips": [("Node.js", "nodedotjs"), ("JWT", "jsonwebtokens")]},
]

CONTACT = {
    "title": "Let’s ship something that works.",
    "line": "Cloud DevOps & Platform roles · relocation and visa sponsorship · global projects.",
}
FOOTER = ("Nesrine Marouani", "Cloud DevOps & Platform Engineer · Tunisia")
