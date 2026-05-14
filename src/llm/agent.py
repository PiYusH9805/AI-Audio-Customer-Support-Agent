import chromadb
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


class CustomerSupportAgent:

    def __init__(self, config):
        self.config = config
        self.client = chromadb.Client()

        self.collection = self.client.get_or_create_collection(
            name="customer_support"
        )

        self.llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",
            temperature=0.3
        )

    async def initialize(self):

        documents = [
            "Customers can return products within 30 days.",
            "Shipping usually takes 5 to 7 business days.",
            "Warranty is valid for 1 year.",
            "Refunds are processed within 5 business days.",
            "Customer support is available 24/7.",
        ]

        for i, doc in enumerate(documents):
            self.collection.add(
                documents=[doc],
                ids=[str(i)],
                metadatas=[{"title": f"Doc {i}"}]
            )

    async def _rag_search(self, query: str) -> str:

        results = self.collection.query(
            query_texts=[query],
            n_results=3,
            include=['documents', 'metadatas']
        )

        formatted_results = []

        for doc, meta in zip(
                results['documents'][0],
                results['metadatas'][0]
        ):
            formatted_results.append(
                f"**{meta['title']}**\n{doc}"
            )

        return "\n\n".join(formatted_results)

    async def process_query(self, query: str) -> str:

        context = await self._rag_search(query)

        prompt = f"""
        You are a customer support AI assistant.

        Answer only from the provided context.

        Context:
        {context}

        Question:
        {query}
        """

        response = self.llm.invoke(prompt)

        return response.content
