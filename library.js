// 앱처럼 제목·메모·카테고리·키워드에서 찾는다. 입력한 내용은 이 페이지 밖으로 나가지 않는다.
const input = document.querySelector('#library-search');
const rows = [...document.querySelectorAll('.row')];
const count = document.querySelector('#library-count');
const none = document.querySelector('.none');
const tries = [...document.querySelectorAll('.tries button')];
const fields = rows.map((row) => [...row.querySelectorAll('[data-text]')]);
fields.flat().forEach((field) => (field.dataset.text = field.textContent));

function paint(field, word) {
  const text = field.dataset.text;
  const at = word ? text.toLowerCase().indexOf(word) : -1;
  if (at < 0) return void (field.textContent = text);
  const mark = document.createElement('mark');
  mark.textContent = text.slice(at, at + word.length);
  field.replaceChildren(text.slice(0, at), mark, text.slice(at + word.length));
}

function search() {
  const word = input.value.trim().toLowerCase();
  let found = 0;
  rows.forEach((row, index) => {
    const match = fields[index].some((field) => field.dataset.text.toLowerCase().includes(word));
    row.hidden = !match;
    if (match) found += 1;
    fields[index].forEach((field) => paint(field, word));
  });
  count.textContent = `${found}개`;
  none.hidden = found > 0;
  tries.forEach((button) => button.setAttribute('aria-pressed', String(button.textContent === input.value.trim())));
}

input.addEventListener('input', search);
tries.forEach((button) =>
  button.addEventListener('click', () => {
    input.value = button.getAttribute('aria-pressed') === 'true' ? '' : button.textContent;
    search();
  }));
document.querySelector('.tries').hidden = false;
input.disabled = false;
