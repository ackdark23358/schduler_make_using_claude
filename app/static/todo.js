const DAY_NAMES = ['일요일', '월요일', '화요일', '수요일', '목요일', '금요일', '토요일'];

let todoItems = [];
const todayStr = localDateString(new Date());

document.addEventListener('DOMContentLoaded', () => {
    const now = new Date();
    document.getElementById('todoDate').textContent =
        `${DAY_NAMES[now.getDay()]} | ${now.getFullYear()}년 ${now.getMonth() + 1}월 ${now.getDate()}일`;
    loadTodo();
});

function localDateString(d) {
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}

function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = str ?? '';
    return div.innerHTML;
}

async function loadTodo() {
    const list = document.getElementById('todoList');
    try {
        const res = await fetch(`/api/todo?date=${todayStr}`);
        if (!res.ok) throw new Error(res.statusText);
        const data = await res.json();
        todoItems = data.items;
        renderList();
        updateProgress();
        renderDayStatus(data.progress);
    } catch (err) {
        console.error(err);
        list.innerHTML = '<li class="error">할일을 불러올 수 없습니다.</li>';
    }
}

function renderList() {
    const list = document.getElementById('todoList');
    if (todoItems.length === 0) {
        list.innerHTML = '<li class="empty">오늘 진행할 마일스톤이 없습니다.</li>';
        return;
    }

    list.innerHTML = todoItems.map(item => {
        const desc = item.milestone ? item.milestone.description : '';
        const tag = item.is_daily
            ? '<span class="todo-tag">매일 반복</span>'
            : '<span class="todo-tag milestone">마일스톤</span>';
        return `
            <li class="todo-item ${item.checked ? 'done' : ''}" data-id="${item.activity_id}">
                <label>
                    <input type="checkbox" ${item.checked ? 'checked' : ''}>
                    <div class="todo-body">
                        <span class="todo-name">${escapeHtml(item.emoji)} ${escapeHtml(item.name)}</span>
                        ${desc ? `<span class="todo-desc">${escapeHtml(desc)}</span>` : ''}
                    </div>
                    ${tag}
                </label>
            </li>`;
    }).join('');

    list.querySelectorAll('.todo-item input').forEach(input => {
        input.addEventListener('change', onToggle);
    });
}

async function onToggle(e) {
    const input = e.target;
    const li = input.closest('.todo-item');
    const id = Number(li.dataset.id);
    const item = todoItems.find(i => i.activity_id === id);
    const checked = input.checked;

    item.checked = checked;
    li.classList.toggle('done', checked);
    updateProgress();

    try {
        const res = await fetch(`/api/todo/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ date: todayStr, checked })
        });
        if (!res.ok) throw new Error(res.statusText);
        renderDayStatus((await res.json()).progress);
    } catch (err) {
        console.error(err);
        item.checked = !checked;
        input.checked = !checked;
        li.classList.toggle('done', !checked);
        updateProgress();
        alert('저장에 실패했습니다. 다시 시도해주세요.');
    }
}

function renderDayStatus(progress) {
    const el = document.getElementById('dayStatus');
    el.classList.toggle('completed', progress.completed);
    if (progress.completed) {
        const t = new Date(progress.completed_at);
        const time = `${String(t.getHours()).padStart(2, '0')}:${String(t.getMinutes()).padStart(2, '0')}`;
        el.textContent = `🏆 오늘의 진행 완료! (${time} 달성 · 저장됨)`;
    } else {
        el.textContent = '⏳ 오늘의 진행 중';
    }
}

function setGauge(fillId, done, total) {
    const pct = total === 0 ? 0 : Math.round((done / total) * 100);
    document.getElementById(fillId).style.width = `${pct}%`;
    return pct;
}

function updateProgress() {
    const total = todoItems.length;
    const done = todoItems.filter(i => i.checked).length;
    const pct = setGauge('gaugeFill', done, total);

    const gauge = document.getElementById('gauge');
    gauge.setAttribute('aria-valuenow', pct);
    gauge.classList.toggle('complete', total > 0 && done === total);
    document.getElementById('gaugeLabel').textContent = total > 0 && done === total ? '100% 🎉' : `${pct}%`;
    document.getElementById('progressCount').textContent = `${done} / ${total} 완료`;

    const daily = todoItems.filter(i => i.is_daily);
    const milestones = todoItems.filter(i => !i.is_daily);
    const dailyDone = daily.filter(i => i.checked).length;
    const msDone = milestones.filter(i => i.checked).length;
    setGauge('dailyFill', dailyDone, daily.length);
    setGauge('milestoneFill', msDone, milestones.length);
    document.getElementById('dailyCount').textContent = `${dailyDone} / ${daily.length}`;
    document.getElementById('milestoneCount').textContent = `${msDone} / ${milestones.length}`;
}
