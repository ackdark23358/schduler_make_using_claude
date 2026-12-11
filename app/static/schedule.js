const DAYS = ['월요일', '화요일', '수요일', '목요일', '금요일', '토요일', '일요일'];

document.addEventListener('DOMContentLoaded', loadSchedule);

async function loadSchedule() {
    try {
        const response = await fetch('/api/activities');
        const activities = await response.json();

        // Group activities by day
        const grouped = {};
        for (let i = 0; i < 7; i++) {
            grouped[i] = [];
        }

        activities.forEach(activity => {
            if (grouped[activity.day_of_week]) {
                grouped[activity.day_of_week].push(activity);
            }
        });

        // Build table row
        let html = '<tr>';
        for (let day = 0; day < 7; day++) {
            html += `<td class="day-cell">
                <div class="day-title">${DAYS[day]}</div>
                <div class="activity-list">`;

            grouped[day].forEach(activity => {
                const checkedClass = activity.completed ? 'completed' : '';
                html += `<div class="activity ${activity.color_class} ${checkedClass}">
                              ${activity.emoji} ${activity.name}
                        </div>`;
            });

            if (grouped[day].length === 0) {
                html += '<p class="empty">목표 없음</p>';
            }

            html += `</div>
            </td>`;
        }
        html += '</tr>';

        document.getElementById('scheduleBody').innerHTML = html;
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('scheduleBody').innerHTML = '<tr><td colspan="7" class="error">일정을 불러올 수 없습니다.</td></tr>';
    }
}
