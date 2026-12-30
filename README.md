# Docker-in-Docker on RHEL

This lab runs a Docker daemon inside a container on RHEL 10. The host Docker engine runs the outer `lab-dind` container; the inner daemon runs its own `hello-world` container. The two engines have separate container and image stores.

## Prerequisites

- RHEL with a working, running Docker Engine and permission to use it
- Internet access to pull images from Docker Hub
- A disposable or trusted lab environment

**Security:** DinD uses `--privileged`, which grants broad access to the host. Do not run untrusted workloads this way or expose the inner Docker API. For normal workloads, use the host Docker engine without privileged mode.

## Step 1: Pull the DinD image

```bash
docker pull docker:dind
```

![Image pulled](screenshots/01-pull-dind.png)

## Step 2: Start the outer container

```bash
docker run -d --privileged --name lab-dind docker:dind
```

No Docker API port is published to the host. Wait for the inner daemon to start before continuing.

![Outer container started](screenshots/02-start-dind.png)

## Step 3: Check the host engine

```bash
docker ps
```

![Host container list](screenshots/03-outer-container.png)

## Step 4: Check the inner engine

```bash
docker exec lab-dind docker version
```

The server section is the inner daemon's version.

![Inner engine version](screenshots/04-inner-engine.png)

## Step 5: Run a container inside DinD

```bash
docker exec lab-dind docker run hello-world
```

Expect the Hello from Docker message.

![Inner hello-world](screenshots/05-inner-hello-world.png)

## Step 6: Inspect inner containers

```bash
docker exec lab-dind docker ps -a
```

The hello-world container should show `Exited (0)`.

![Inner container list](screenshots/06-inner-containers.png)

## Clean up

```bash
docker stop lab-dind
docker rm -v lab-dind
```

This removes the lab container and its anonymous volumes, including the inner engine's data. Do not use it if you need to keep that data. If the name already exists, inspect it before removing anything.

## PDF

See [the illustrated walkthrough](RHEL-Docker-in-Docker-Walkthrough.pdf).
