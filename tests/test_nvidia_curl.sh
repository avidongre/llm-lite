stream=true
NVIDIA_API_KEY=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
if [ "$stream" = true ]; then
    accept_header='Accept: text/event-stream'
else
    accept_header='Accept: application/json'
fi

cat > payload.json <<JSON
{
  "model": "google/gemma-4-31b-it",
  "messages": [{"role":"user","content":"what model are you ?"}],
  "max_tokens": 16384,
  "temperature": 1.00,
  "top_p": 0.95,
  "stream": true,
  "chat_template_kwargs": {"enable_thinking":true}
}
JSON

curl https://integrate.api.nvidia.com/v1/chat/completions \
  -H "Authorization: Bearer $NVIDIA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "$accept_header" \
  -d @payload.json
