from flask import Flask, render_template, request, jsonify, Response, stream_with_context
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)


def build_client():
    key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    base = os.getenv("DEEPSEEK_BASE_URL", "").strip()
    if not key:
        raise ValueError("后端 .env 中 DEEPSEEK_API_KEY 未配置")
    if not base:
        raise ValueError("后端 .env 中 DEEPSEEK_BASE_URL 未配置")
    return OpenAI(api_key=key, base_url=base)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/stream", methods=["POST"])
def stream():
    try:
        data = request.get_json(silent=True) or {}
        product = (data.get("productName") or "").strip()
        category = (data.get("category") or "").strip()
        audience = (data.get("audience") or "").strip()
        duration = (data.get("duration") or "").strip()
        extra = (data.get("extra") or "").strip()
        model = (data.get("model") or "").strip()
        temperature = float(data.get("temperature", 1.0))
        temperature = max(0.0, min(1.5, temperature))
        max_tokens = int(data.get("max_tokens", 2200))
        max_tokens = max(400, min(8000, max_tokens))
        prompt_template = (data.get("promptTemplate") or "").strip()

        if not product or not audience:
            return jsonify({"error": "产品名称、目标人群不能为空"}), 400

        prompt = prompt_template.format(
            product=product,
            category=category,
            audience=audience,
            duration=duration
        )
        if extra:
            prompt += f"\n【额外要求】\n{extra}"

        client = build_client()
        params = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "你是资深直播带货脚本策划，写主播+助播一问一答的口语直播脚本。固定分为：开场留人、产品讲解、互动答疑、逼单促单、上链接指引、福利说明、收尾下播。逼单要有库存紧张、限时福利、比价提醒；上链接部分讲清楚怎么下单、规格、售后保障；结尾引导关注、预告下一场。不要书面化，适合直播间直接朗读。"
                },
                {"role": "user", "content": prompt},
            ],
            "max_tokens": max_tokens,
            "stream": True,
        }
        if model != "deepseek-reasoner":
            params["temperature"] = temperature

        def generator():
            try:
                for chunk in client.chat.completions.create(**params):
                    if chunk.choices and chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content
            except Exception as e:
                app.logger.error(f"流式内部异常: {e}")
                yield f"\n【生成中断】{e}"

        return Response(stream_with_context(generator()), mimetype="text/plain")

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": f"{type(e).__name__}: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True, port=8771)
