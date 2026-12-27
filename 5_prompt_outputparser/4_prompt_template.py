from langchain_core.prompts import PromptTemplate


prompt_template = PromptTemplate.from_template(
    "请用通俗的语言解释 {concept} 的概念"
)

print(type(prompt_template))
print(prompt_template)

result = prompt_template.format(concept="大语言模型")
print(type(result))
print(result)