import asyncio
import json
from unittest.mock import MagicMock, AsyncMock, patch
import pytest
from counselor import AICounselSystem

# Mock response structure
class MockChoice:
    def __init__(self, content):
        self.message = MagicMock()
        self.message.content = content

class MockResponse:
    def __init__(self, content):
        self.choices = [MockChoice(content)]

@pytest.mark.asyncio
async def test_aicounsel_system():
    # Mock config data
    config_data = {
        "counselors": [
            {
                "name": "TestCounselor1",
                "model": "gpt-3.5-turbo",
                "role": "Role1"
            },
            {
                "name": "TestCounselor2",
                "model": "gpt-4",
                "role": "Role2"
            }
        ],
        "fuser": {
            "model": "gpt-4",
            "system_message": "Fuse it."
        }
    }

    # Mock file reading for config
    with patch("builtins.open", new_callable=MagicMock) as mock_open:
        mock_file = MagicMock()
        mock_file.__enter__.return_value.read.return_value = json.dumps(config_data)
        mock_open.return_value = mock_file

        # Initialize system (mocks loading config)
        with patch("json.load", return_value=config_data):
            # Patch OpenAI client
            with patch("counselor.AsyncOpenAI") as MockClient:
                mock_client_instance = MockClient.return_value

                # Setup mock responses for chat completions
                async def mock_create(*args, **kwargs):
                    messages = kwargs.get("messages", [])
                    user_content = messages[-1]["content"]
                    if "Original User Query" in user_content:
                        return MockResponse("Fused Answer")
                    else:
                        return MockResponse(f"Advice for {user_content}")

                mock_client_instance.chat.completions.create = AsyncMock(side_effect=mock_create)

                system = AICounselSystem("dummy_config.json")

                prompt = "Test Query"
                result = await system.process_query(prompt)

                # Verify structure
                assert "counsel" in result
                assert "fused_response" in result
                assert len(result["counsel"]) == 2
                assert result["counsel"][0]["advice"] == "Advice for Test Query"
                assert result["counsel"][1]["advice"] == "Advice for Test Query"
                assert result["fused_response"] == "Fused Answer"

                print("Test passed!")

if __name__ == "__main__":
    asyncio.run(test_aicounsel_system())
