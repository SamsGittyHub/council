import asyncio
import json
import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

class AICounselSystem:
    def __init__(self, config_path: str = "config.json"):
        with open(config_path, 'r') as f:
            self.config = json.load(f)

        # Initialize OpenAI client.
        # Expecting OPENAI_API_KEY in environment variables.
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    async def _get_model_response(self, prompt: str, system_role: str, model: str) -> str:
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_role},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error retrieving response: {str(e)}"

    async def get_counselors_advice(self, prompt: str) -> List[Dict[str, str]]:
        tasks = []
        counselors = self.config.get("counselors", [])

        for counselor in counselors:
            # Check provider if we want to support multiple providers later
            # provider = counselor.get("provider", "openai")

            tasks.append(
                self._get_model_response(
                    prompt,
                    counselor["role"],
                    counselor["model"]
                )
            )

        results = await asyncio.gather(*tasks)

        advice_list = []
        for counselor, advice in zip(counselors, results):
            advice_list.append({
                "name": counselor["name"],
                "advice": advice
            })
        return advice_list

    async def fuse_advice(self, prompt: str, advice_list: List[Dict[str, str]]) -> str:
        fuser_config = self.config.get("fuser", {})

        # Construct the context for the fuser
        fusion_prompt = f"Original User Query: {prompt}\n\n"
        fusion_prompt += "Counselor Advice:\n"
        for item in advice_list:
            fusion_prompt += f"--- {item['name']} ---\n{item['advice']}\n\n"

        system_message = fuser_config.get("system_message", "Synthesize the advice.")
        model = fuser_config.get("model", "gpt-4")

        return await self._get_model_response(fusion_prompt, system_message, model)

    async def process_query(self, prompt: str) -> Dict[str, Any]:
        """
        Runs the full process: gets counsel and fuses it.
        Returns a dictionary with 'counsel' (list) and 'fused_response' (str).
        """
        advice_list = await self.get_counselors_advice(prompt)
        final_answer = await self.fuse_advice(prompt, advice_list)

        return {
            "counsel": advice_list,
            "fused_response": final_answer
        }
