
from langchain_core.messages import AIMessage


class MockLLM:
    """
    Temporary local LLM substitute.
    Returns predefined responses without making API calls.
    """

    def invoke(self, prompt, **kwargs):
        return AIMessage(
            content=(
                "MOCK LLM RESPONSE:\n"
                "I will investigate the reported network issue by "
                "collecting device information, checking VLAN and trunk "
                "configuration, and testing connectivity. "
                "I will use the collected evidence to identify the "
                "probable root cause and recommend corrective actions."
            )
        )


llm = MockLLM()


def get_llm():
    return llm

