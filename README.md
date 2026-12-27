> **Technology Stack**  
> ![Python](https://img.shields.io/badge/Python->=3.15-3776AB?style=for-the-badge&logo=python&logoColor=fff "Python")
> ![Typer](https://img.shields.io/badge/Typer-fff?style=for-the-badge&logo=typer&logoColor=000 "Typer")
> ![Rich](https://img.shields.io/badge/Rich-fff?style=for-the-badge&logo=rich&logoColor=fae742 "Rich")
> ![Pydantic](https://img.shields.io/badge/Pydantic-fff?style=for-the-badge&logo=pydantic&logoColor=E92063 "Pydantic")

> **Development/Testing Tools**  
> ![poetry](https://img.shields.io/badge/poetry-fff?style=for-the-badge&logo=poetry&logoColor=60A5FA "poetry")
> ![pytest](https://img.shields.io/badge/pytest-fff?style=for-the-badge&logo=pytest&logoColor=0A9EDC "pytest")

---

# Persona Bench

A benchmark for evaluating how well a small LLM (≤ 8B parameters) adheres to a given personality description, using short messages and progressively stressing the model until its context window is full.

## Table of Contents

- [Why This Project](#why-this-project)
- [Design & Architecture](#design-and-architecture)

## <a name="why-this-project">Why this project</a>

After writing my last [article](https://the-curiosity-lab.vercel.app/en/articles/entry-1), I decided to create a reliable way to evaluate which models could handle conversations with Raven.

The model must meet at least two requirements:

1. It must be able to maintain her personality throughout the conversation.
2. It must be fast.

This project aims to help me achieve these goals.  
I'll test different models and personalities to determine which combination works best for Raven.

> And, more importantly, I want to preserve my own ability to think, experiment, and make decisions.  
> I know I could simply use a frontier model, feed it Raven's data, and call it a day. But keeping control of the process and making thoughtful decisions along the way are important to me.

## <a name="design-and-architecture">Design & Architecture</a>

> Adapters depend only on the public API, which depends on the engine.

```mermaid
flowchart TD
    subgraph adapters
        cli["cli.py"]
        notebook["notebook.py"]
    end

    api["api.py"]

    subgraph engine
        db["db.py"]
        seed["seed.py"]
        repository["repository.py"]
        models["models.py"]
        schema[("schema.sql")]
    end

    cli -->|query_models, setup| api
    notebook -->|query_models, setup| api

    api -->|database, init_db| db
    api -->|db_seed| seed
    api -->|get_model_list| repository
    api -->|ModelCard| models

    seed -->|add_model| repository
    repository -->|ModelCard| models
    db -.->|reads at runtime| schema
```
