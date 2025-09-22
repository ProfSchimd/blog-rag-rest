# Running RAG with a REST server

Companion repository for the post Exposing RAG in a REST API.

> [!warning]
> Before running the code be sure to have Ollama up and running on your local machine


## Set up the environment
```shell
python -m venv .venv
source .venv/bin/activate 
# On Windows 🔽
# .venv/Scripts/activate.bat

pip install langchain langchain-community langchainhub langchain-ollama
pip install Flask flask-cors
```

## Running and interrogating the RAG
Then run the server with
```shell
flask --app main.py run
```

Start a web server for the `index.html` file in this repository (opening it may give you CORS problems). If you don't have a preferred dev HTTP server, you can use the built-in **developer only** web server from the `http.server` Python module.

```shell
python -m http.server
```

If everything went right, you have now a frontend to your RAG system.

> [!important]
> Based on the model you choose and on the hardware you have available, the LLM may take a long time before producing the answer. This may trigger timeout on the web page. Streaming is the subject of a future post, for now you can use a faster model or increase the timeout of the `fetch` call.
