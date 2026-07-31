                                  Enterprise Document Intelligence Platform

                                         +----------------------+
                                         |      Streamlit UI    |
                                         +----------+-----------+
                                                    |
                                                    |
                                         REST / Python API
                                                    |
                                                    ▼
                                  +-----------------------------+
                                  |      EDIP Application       |
                                  +-----------------------------+
                                  |                             |
                                  |  Document Ingestion         |
                                  |  Retrieval Engine           |
                                  |  Prompt Builder             |
                                  |  Response Generator         |
                                  |  Evaluation Engine          |
                                  |                             |
                                  +------+----------+-----------+
                                         |          |
                          Embeddings      |          | Retrieval
                                         |          |
                         +---------------+          +----------------+
                         |                                   |
                         ▼                                   ▼
               +-------------------+              +--------------------+
               | OpenAI Embeddings |              | Chroma Vector DB   |
               +-------------------+              +--------------------+
                         |
                         |
                         ▼
                 +------------------+
                 | GPT-5 Generation |
                 +------------------+

                         |
                         ▼
                 +------------------+
                 | LangSmith Trace  |
                 +------------------+

                         |
                         ▼
                   +-------------+
                   |   MLflow    |
                   +-------------+