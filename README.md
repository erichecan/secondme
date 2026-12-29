# SecondMe

![SecondMe agent workspace](assets/readme/secondme-hero.svg)

> A workspace for building and running personal AI projects.

This repository brings together an application server, dashboard, project workspaces, scripts, workflows, and agent resources. It is organized as a practical home for developing and operating connected AI projects.

## Start here

The root `package.json` defines the JavaScript dependencies. Review the project’s deployment and local setup files before starting a service, then configure its required environment variables locally.

Useful areas include:

- `server/` — application server
- `dashboard/` — dashboard interface
- `projects/` — individual project workspaces
- `workflows/` and `skills/` — agent workflow resources

Keep credentials and local runtime data out of commits.

## 工程方法

我做复杂系统坚持架构先行：先定边界与契约，再用类型检查、单元测试和 CI 持续验证规则；每一步都可检查，最后由人审阅实际结果。
