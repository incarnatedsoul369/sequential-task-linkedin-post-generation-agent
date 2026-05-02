from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import tool

DuckEngine = DuckDuckGoSearchRun

@tool('Searching Tool', description='''Search latest news, weather and real-time updates
      After Tool Result:
      - Extract only relevant information
      - Ignore unrelated results.
      - Summarize clearly in bullet points.
      ''')
def DuckSearchTool(query: str) -> str:
  '''Search only Latest News, Weather and Real-Time updates.
  
  Useful for:
  - Current events, news or recent updates.
  - Information about people, places or topics which require latest data
  
  Do not use for:
  - Mathematical Analysis.
  - General knowledge or Factual Knowledge
  - Information which model can answer directly.
  
  Input: A clear search query describing what to look for
  Output: Relevant information retrieved from web
  '''
  search = DuckEngine.invoke(query)
  return search