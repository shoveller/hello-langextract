import textwrap

import langextract as lx

# 추출 과제 정의
prompt = textwrap.dedent("""\
    세이노의 가르침에서 다음 정보를 추출하라:
    - 교훈: 글이 전하는 핵심 메시지
    - 실행 행동: 권장하는 구체적 행동이나 태도
    - 마음가짐: 표현된 감정, 마음 상태
    - 관계 유형: 강조하는 사람 간 관계의 성격
    - 자기 역할: 자신에 대한 인식이나 책임감

    추출 시 반드시 원문을 그대로 사용하라. 의역하거나 중복하지 마라.""")

# 고품질 예시 제공
examples = [
  lx.data.ExampleData(
    text='남을 원망하지 말고 스스로 일어나라.',
    extractions=[
      lx.data.Extraction(
        extraction_class='교훈',
        extraction_text='남을 원망하지 말라',
        attributes={'중요도': '높음'},
      ),
      lx.data.Extraction(
        extraction_class='실행 행동',
        extraction_text='스스로 일어나라',
        attributes={'강조점': '자기 책임'},
      ),
      lx.data.Extraction(
        extraction_class='마음가짐',
        extraction_text='원망하지 말라',
        attributes={'태도': '냉정함'},
      ),
    ],
  )
]

# The input text to be processed
input_text = """
3. 이미 부자로 살고 있는 사람들을 위한 글 들은 실리지 않는다.
이미 뭐 알고들 있겠지만, 내가 쓰는 대부분의 글들 은 '경쟁에서 떳떳하게 살아남기'와 관련된 글이기 에 인류의 평화나 행복 등과는 거리가 멀다. 이게 문 제다. "원수를 사랑하라"라는 말같이 비록 개인에게 는 종종 고통스러울 때도 있지만(영화 <밀양〉도 그런 면 을 보여 준다) 듣는 이로 하여금 욕심이나 미움, 질투 따위를 버리게 하고 잠시나마 착하고 선한 마음을 갖도록 하는 말을 내가 한다면, 궁극적으로는 세상 을 더 아름답고 더 살 만한 곳으로 만드는 데 기여하 게 되겠지만, 내가 전하는 메시지들 중 상당수는 '만 인의 만인에 대한 투쟁'에서 이기는 법을 알려 주는 내용이다.
예를 들어 내 글을 읽고 모두가 다 협상 방법에 능 숙하게 된다면 모든 협상이 다 어려워질 수도 있으며 모두가 다 부동산 경매시장에 뛰어든다면 경매시 장은 투자 매력을 상실하게 될 것이다. 물론 내 글을 읽는 사람들 중 절반 이상은, 아니 어쩌면 90%는, 내가 말하는 내용을 무시하거나 때로는 경멸할 것이다.
"""

# Run the extraction
result = lx.extract(
  text_or_documents=input_text,
  prompt_description=prompt,
  examples=examples,
  model_id='gemini-2.5-flash',
)

# Save the results to a JSONL file
lx.io.save_annotated_documents(
  iter(result), output_name='extraction_results.jsonl', output_dir='.'
)

# Generate the visualization from the file
html_content = lx.visualize('extraction_results.jsonl')
with open('index.html', 'w', encoding='utf-8') as f:
  if hasattr(html_content, 'data'):
    f.write(html_content.data)  # For Jupyter/Colab
  else:
    f.write(html_content)
