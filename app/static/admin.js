const DAYS = ['월', '화', '수', '목', '금', '토', '일'];
const CATEGORIES = {
    'daily': '매일 반복',
    'algorithm': '알고리즘',
    'ai': 'AI',
    'book': 'IT 자기개발 1',
    'reading': 'IT 자기개발 2',
    'development': 'IT 개발',
    'multimedia': '멀티미디어학',
    'autonomous': '자율학습'
};

function getCategoryColorClass(category) {
    const colorMap = {
        'daily': 'newsletter',
        'algorithm': 'algorithm',
        'ai': 'ai',
        'book': 'book',
        'reading': 'reading',
        'development': 'development',
        'multimedia': 'multimedia',
        'autonomous': 'autonomous'
    };

    if (colorMap[category]) {
        return colorMap[category];
    }

    return category.toLowerCase().replace(/\s+/g, '-');
}

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('activityForm');
    form.addEventListener('submit', handleActivitySubmit);

    // Emoji picker functionality
    const emojiButtons = document.querySelectorAll('.emoji-btn');
    emojiButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            const emoji = button.dataset.emoji;
            document.getElementById('activityEmoji').value = emoji;
            document.getElementById('selectedEmoji').textContent = emoji;
            emojiButtons.forEach(btn => btn.classList.remove('active'));
            button.classList.add('active');
        });
    });

    // Set initial active button
    const defaultEmoji = document.getElementById('activityEmoji').value;
    const defaultButton = document.querySelector(`.emoji-btn[data-emoji="${defaultEmoji}"]`);
    if (defaultButton) {
        defaultButton.classList.add('active');
    }

    loadActivities();
});

async function handleActivitySubmit(e) {
    e.preventDefault();

    const formData = new FormData(document.getElementById('activityForm'));
    const category = formData.get('category').trim();
    const dayOfWeek = parseInt(formData.get('day_of_week'));

    const daysToAdd = dayOfWeek === 7 ? [0, 1, 2, 3, 4, 5, 6] : [dayOfWeek];
    const isDaily = dayOfWeek === 7;

    try {
        for (const day of daysToAdd) {
            const data = {
                name: formData.get('name'),
                emoji: formData.get('emoji'),
                day_of_week: day,
                category: category,
                is_daily: isDaily,
                color_class: getCategoryColorClass(category)
            };

            const response = await fetch('/api/activities', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            if (!response.ok) {
                alert('오류가 발생했습니다.');
                return;
            }
        }

        document.getElementById('activityForm').reset();
        loadActivities();
        const dayCount = daysToAdd.length;
        alert(`${dayCount}개 요일에 목표가 추가되었습니다!`);
    } catch (error) {
        console.error('Error:', error);
        alert('오류가 발생했습니다.');
    }
}

async function loadActivities() {
    try {
        const response = await fetch('/api/activities');
        const activities = await response.json();

        const container = document.getElementById('activitiesList');

        const grouped = {};
        activities.forEach(activity => {
            if (!grouped[activity.day_of_week]) {
                grouped[activity.day_of_week] = [];
            }
            grouped[activity.day_of_week].push(activity);
        });

        let html = '';
        for (let day = 0; day < 7; day++) {
            html += `<div class="day-activities">
                <h3>${DAYS[day]}요일</h3>
                <div class="activities">`;

            if (grouped[day]) {
                grouped[day].forEach(activity => {
                    html += `<div class="activity-item">
                        <div class="activity-info">
                            <span class="emoji">${activity.emoji}</span>
                            <div>
                                <strong>${activity.name}</strong>
                                <small>${CATEGORIES[activity.category]}</small>
                                ${activity.is_daily ? '<small class="daily-badge">매일</small>' : ''}
                            </div>
                        </div>
                        <button class="btn btn-delete" onclick="deleteActivity(${activity.id})">삭제</button>
                    </div>`;
                });
            } else {
                html += '<p class="empty">목표 없음</p>';
            }

            html += `</div></div>`;
        }

        container.innerHTML = html;
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('activitiesList').innerHTML = '<p class="error">목표를 불러올 수 없습니다.</p>';
    }
}

async function deleteActivity(id) {
    if (confirm('정말 삭제하시겠습니까?')) {
        try {
            const response = await fetch(`/api/activities/${id}`, {
                method: 'DELETE'
            });

            if (response.ok) {
                loadActivities();
                alert('목표가 삭제되었습니다!');
            } else {
                alert('오류가 발생했습니다.');
            }
        } catch (error) {
            console.error('Error:', error);
            alert('오류가 발생했습니다.');
        }
    }
}
