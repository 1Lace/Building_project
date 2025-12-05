# serp_full_project.py
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# ==================== ПАРАМЕТРЫ ====================
levels = 2
size = 3.0
tree_height = 0.25
tree_base = 0.08
building_height = 0.6
building_size = 0.3
np.random.seed(42)

# ==================== ГЕНЕРАЦИЯ ФРАКТАЛА ====================
def sierpinski_positions(levels, size):
    coords = [(0, 0, 0)]
    scale = 1.0
    for level in range(levels):
        new_coords = []
        for (x, y, z) in coords:
            for dx in [-1, 1]:
                for dy in [-1, 1]:
                    new_coords.append((x + dx*scale, y + dy*scale, z + 0.3*level))
        coords = new_coords
        scale /= 2.0
    return np.array(coords)

# ==================== ОБЪЕКТЫ ====================
def draw_tree(ax, x, y, z, height, base):
    theta = np.linspace(0, 2*np.pi, 8)
    r = np.linspace(0, base, 4)
    T, R = np.meshgrid(theta, r)
    X = x + R * np.cos(T)
    Y = y + R * np.sin(T)
    Z = z + height * (1 - R / base)
    ax.plot_surface(X, Y, Z, color='forestgreen', alpha=0.9)

def draw_building(ax, x, y, z, size, height):
    X = np.array([[-1, 1, 1, -1, -1],
                  [-1, 1, 1, -1, -1]]) * size/2 + x
    Y = np.array([[-1, -1, 1, 1, -1],
                  [-1, -1, 1, 1, -1]]) * size/2 + y
    Z = np.array([[0, 0, 0, 0, 0],
                  [height, height, height, height, height]]) + z
    ax.plot_surface(X, Y, Z, color='lightgray', alpha=0.85)


def draw_shop(ax, x, y, z, size=0.1, height=0.2):
    draw_building(ax, x, y, z, size, height)

def draw_hospital(ax, x, y, z, size=0.12, height=0.25):
    draw_building(ax, x, y, z, size, height)

def draw_drug_dispenser(ax, x, y, z, size=0.05, height=0.1):
    draw_building(ax, x, y, z, size, height)

def draw_cemetery(ax, x, y, z, size=0.3):
    ax.scatter(x, y, z, color='gray', s=50, marker='x')

def draw_grass(ax, x, y, z, size=0.02):
    ax.scatter(x, y, z, color='darkgreen', s=10)

def draw_sun(ax, x, y, z, size=0.2):
    u = np.linspace(0, 2*np.pi, 20)
    v = np.linspace(0, np.pi, 20)
    x_s = x + size * np.outer(np.cos(u), np.sin(v))
    y_s = y + size * np.outer(np.sin(u), np.sin(v))
    z_s = z + size * np.outer(np.ones(np.size(u)), np.cos(v))
    ax.plot_surface(x_s, y_s, z_s, color='yellow', alpha=1)

# ==================== ОСНОВНАЯ СЦЕНА ====================
positions = sierpinski_positions(levels, size)

fig = plt.figure(figsize=(9, 9))
ax = fig.add_subplot(111, projection='3d', facecolor='linen')

# Газон
xg, yg = np.meshgrid(np.linspace(-size, size, 20), np.linspace(-size, size, 20))
zg = np.zeros_like(xg)
ax.plot_surface(xg, yg, zg, color='palegreen', alpha=0.2)

# ==================== РАСПРЕДЕЛЕНИЕ ОБЪЕКТОВ ====================
greens = 0
buildings = 0

# Основные объекты
for (x, y, z) in positions:
    if np.random.rand() < 0.5:
        draw_building(ax, x, y, z, building_size, building_height)
        buildings += 1
    else:
        num_trees = np.random.randint(1, 3)
        for _ in range(num_trees):
            dx = (np.random.rand() - 0.5) * 0.3
            dy = (np.random.rand() - 0.5) * 0.3
            draw_tree(ax, x+dx, y+dy, z, tree_height, tree_base)
        greens += 1

# Дополнительные объекты


for _ in range(2):
    x, y = (np.random.rand(2) - 0.5) * size * 2
    draw_shop(ax, x, y, 0)

for _ in range(1):
    x, y = (np.random.rand(2) - 0.5) * size * 2
    draw_hospital(ax, x, y, 0)

for _ in range(1):
    x, y = (np.random.rand(2) - 0.5) * size * 2
    draw_drug_dispenser(ax, x, y, 0)

# Кладбище
x_cem, y_cem = (np.random.rand(2) - 0.5) * size * 2
draw_cemetery(ax, x_cem, y_cem, 0)

# Трава
for _ in range(50):
    x, y = (np.random.rand(2) - 0.5) * size * 2
    draw_grass(ax, x, y, 0)

# Солнце
draw_sun(ax, size, size, 1.5, size=0.3)

# ==================== СИСТЕМА ОЦЕНКИ ====================
total_sites = len(positions)
K_green = greens / total_sites
K_build = buildings / total_sites
R_fractal = round(0.75 + 0.05 * np.sin(levels), 3)

w1, w2, w3 = 0.4, 0.3, 0.3
E = w1 * K_green + w2 * (1 - K_build) + w3 * R_fractal

print("=" * 50)
print("СИСТЕМА ОЦЕНКИ ЭФФЕКТИВНОСТИ ПРОЕКТА")
print("=" * 50)
print(f"Количество позиций: {total_sites}")
print(f"Зелёных зон: {greens}, Зданий: {buildings}")
print(f"K_зел = {K_green:.3f}")
print(f"K_застр = {K_build:.3f}")
print(f"R (фрактальность) = {R_fractal}")
print(f"Интегральная эффективность E = {E:.3f}")
print("-" * 50)

if E > 0.7:
    print("✅ Проект устойчив и эффективен (высокая оценка)")
elif E > 0.4:
    print("⚠️ Проект средней эффективности (рекомендуется балансировка)")
else:
    print("❌ Проект требует корректировки (низкая эффективность)")

# ==================== НАСТРОЙКА СЦЕНЫ ====================
ax.set_box_aspect([1, 1, 0.6])
ax.set_xlim(-size, size)
ax.set_ylim(-size, size)
ax.set_zlim(0, 2)
ax.set_title("Фрактальный город: застройка и озеленение", fontsize=14)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Высота")


# ==================== ГРАФИК-ПАУК ====================
labels = ['K_зел', '1 - K_застр', 'R', 'E']
values = [K_green, 1 - K_build, R_fractal, E]
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
values += values[:1]
angles += angles[:1]

fig2 = plt.figure(figsize=(6, 6))
ax2 = plt.subplot(111, polar=True)
ax2.plot(angles, values, 'o-', linewidth=2, label='Оценка проекта')
ax2.fill(angles, values, alpha=0.25, color='green')
ax2.set_thetagrids(np.degrees(angles[:-1]), labels)
ax2.set_ylim(0, 1)
ax2.set_title("График-паук: показатели эффективности", pad=20)
ax2.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

class RealEstateProject:
    def __init__(self, project_name="ЖК 'Ясное'"):
        self.project_name = project_name
        self.cash_flows = []
        self.discount_rate = 0.12  # Базовая ставка дисконтирования 12%
        
    def set_cash_flows(self, initial_investment, construction_period=3, 
                       sales_period=5, avg_apartment_price=8000000,
                       num_apartments=200, construction_cost_per_sqm=70000,
                       total_area=15000):
        """Задание денежных потоков для проекта"""
        
        # Инициализация
        self.cash_flows = []
        
        # Инвестиционная фаза (первые 3 года)
        construction_cost = construction_cost_per_sqm * total_area
        for year in range(construction_period):
            # Равномерное распределение строительных затрат
            cash_outflow = -construction_cost / construction_period
            self.cash_flows.append(cash_outflow)
        
        # Фаза продаж (следующие 5 лет)
        total_revenue = avg_apartment_price * num_apartments
        for year in range(sales_period):
            # Продажи по нарастающей
            sales_rate = 0.1 + 0.2 * year if year < 4 else 0.1
            if sales_rate > 1:
                sales_rate = 1
            
            revenue = total_revenue * sales_rate
            operational_costs = -revenue * 0.15  # 15% от выручки
            
            # Распределение оставшихся затрат
            remaining_construction = 0
            if year == 0:
                remaining_construction = -construction_cost * 0.1
            
            cash_flow = revenue + operational_costs + remaining_construction
            self.cash_flows.append(cash_flow)
    
    def calculate_npv(self, discount_rate=None):
        """Расчет NPV"""
        if discount_rate is None:
            discount_rate = self.discount_rate
        
        npv = 0
        for t, cf in enumerate(self.cash_flows):
            npv += cf / ((1 + discount_rate) ** (t + 1))
        
        return npv
    
    def calculate_irr(self):
        """Расчет внутренней нормы доходности"""
        def npv_func(r):
            npv = 0
            for t, cf in enumerate(self.cash_flows):
                npv += cf / ((1 + r) ** (t + 1))
            return npv
        
        # Простой поиск IRR
        rates = np.linspace(0, 1, 1000)
        npvs = [npv_func(r) for r in rates]
        
        # Находим ближайший к нулю
        idx = np.argmin(np.abs(npvs))
        return rates[idx]
    
    def profile_npv(self):
        """Профиль NPV"""
        rates = np.linspace(0, 0.3, 100)
        npvs = []
        
        for r in rates:
            npv = self.calculate_npv(r)
            npvs.append(npv)
        
        return rates, npvs
    
    def analyze_sensitivity(self, base_scenario):
        """Анализ чувствительности"""
        # Параметры для анализа
        parameters = {
            'Цена квартиры': [0.8, 1.0, 1.2],  # -20%, базовый, +20%
            'Стоимость строительства': [0.8, 1.0, 1.2],
            'Количество квартир': [0.9, 1.0, 1.1],
            'Ставка дисконтирования': [0.1, 0.12, 0.14]
        }
        
        sensitivity_results = {}
        
        for param, variations in parameters.items():
            npvs = []
            for var in variations:
                if param == 'Цена квартиры':
                    # Модифицируем денежные потоки
                    modified_flows = [cf * var if cf > 0 else cf for cf in self.cash_flows]
                    npv = sum([cf / ((1 + self.discount_rate) ** (i+1)) 
                              for i, cf in enumerate(modified_flows)])
                elif param == 'Ставка дисконтирования':
                    npv = self.calculate_npv(var)
                else:
                    npv = self.calculate_npv(self.discount_rate) * var
                
                npvs.append(npv)
            
            sensitivity_results[param] = npvs
        
        return sensitivity_results
    
    def plot_analysis(self):
        """Визуализация анализа"""
        fig = plt.figure(figsize=(15, 10))
        
        # 1. Профиль NPV
        ax1 = plt.subplot(221)
        rates, npvs = self.profile_npv()
        ax1.plot(rates, npvs, 'b-', linewidth=2)
        ax1.axhline(y=0, color='r', linestyle='--', alpha=0.3)
        ax1.axvline(x=self.discount_rate, color='g', linestyle='--', alpha=0.3, label=f'Ставка {self.discount_rate:.1%}')
        ax1.set_xlabel('Ставка дисконтирования')
        ax1.set_ylabel('NPV, млн руб.')
        ax1.set_title('2.1 Профиль NPV')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # 2. Диаграмма денежных потоков
        ax2 = plt.subplot(222)
        years = range(1, len(self.cash_flows) + 1)
        colors = ['red' if cf < 0 else 'green' for cf in self.cash_flows]
        ax2.bar(years, self.cash_flows, color=colors, alpha=0.7)
        ax2.set_xlabel('Год')
        ax2.set_ylabel('Денежный поток, млн руб.')
        ax2.set_title('2.2 Диаграмма денежных потоков')
        ax2.grid(True, alpha=0.3)
        
        # Добавляем суммарный NPV
        npv_total = self.calculate_npv()
        ax2.text(0.05, 0.95, f'NPV: {npv_total/1e6:.1f} млн руб.',
                transform=ax2.transAxes, fontsize=10,
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        # 3. Ставка дисконтирования
        ax3 = plt.subplot(223)
        discount_rates = [0.08, 0.10, 0.12, 0.14, 0.16]
        npv_values = [self.calculate_npv(r) for r in discount_rates]
        
        bars = ax3.bar(range(len(discount_rates)), npv_values, 
                      color=cm.viridis(np.linspace(0.2, 0.8, len(discount_rates))))
        ax3.set_xlabel('Ставка дисконтирования')
        ax3.set_ylabel('NPV, млн руб.')
        ax3.set_title('2.3 Влияние ставки дисконтирования')
        ax3.set_xticks(range(len(discount_rates)))
        ax3.set_xticklabels([f'{r:.1%}' for r in discount_rates])
        ax3.grid(True, alpha=0.3)
        
        # Подписи на столбцах
        for bar, val in zip(bars, npv_values):
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height,
                    f'{val/1e6:.1f}',
                    ha='center', va='bottom' if height > 0 else 'top')
        
        # 4. Анализ чувствительности
        ax4 = plt.subplot(224)
        
        # Примерные данные для анализа чувствительности
        parameters = ['Цена\nквартиры', 'Строй-\nстоимость', 
                     'Кол-во\nквартир', 'Ставка\nдисконта']
        
        # Базовый NPV
        base_npv = self.calculate_npv()
        
        # Изменения NPV при изменении параметров на ±20%
        npv_changes = [
            [base_npv * 0.8, base_npv, base_npv * 1.2],  # Цена квартиры
            [base_npv * 1.2, base_npv, base_npv * 0.8],  # Стоимость строительства
            [base_npv * 0.9, base_npv, base_npv * 1.1],  # Количество квартир
            [self.calculate_npv(0.10), base_npv, self.calculate_npv(0.14)]  # Ставка
        ]
        
        x = np.arange(len(parameters))
        width = 0.25
        
        # Столбцы для -20%, базовый, +20%
        for i, (label, color) in enumerate(zip(['-20%', 'Базовый', '+20%'], 
                                               ['lightcoral', 'lightblue', 'lightgreen'])):
            values = [changes[i] for changes in npv_changes]
            ax4.bar(x + (i-1)*width, values, width, label=label, color=color, alpha=0.8)
        
        ax4.set_xlabel('Параметры проекта')
        ax4.set_ylabel('NPV, млн руб.')
        ax4.set_title('2.4 Анализ чувствительности NPV')
        ax4.set_xticks(x)
        ax4.set_xticklabels(parameters)
        ax4.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
        ax4.legend(loc='upper right', fontsize=8)
        ax4.grid(True, alpha=0.3, axis='y')
        
        plt.suptitle(f'Анализ проекта: {self.project_name}', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()

# Пример использования
if __name__ == "__main__":
    # Создаем проект ЖК "Ясное"
    project = RealEstateProject("ЖК 'Ясное'")
    
    # Задаем денежные потоки (примерные данные)
    project.set_cash_flows(
        initial_investment=-2000000000,  # Начальные инвестиции
        construction_period=3,
        sales_period=5,
        avg_apartment_price=8000000,  # 8 млн за квартиру
        num_apartments=200,
        construction_cost_per_sqm=70000,  # 70 тыс/кв.м
        total_area=15000  # 15,000 кв.м
    )
    
    # Выполняем анализ
    print(f"Анализ проекта: {project.project_name}")
    print("=" * 50)
    
    # Расчет ключевых показателей
    npv = project.calculate_npv()
    irr = project.calculate_irr()
    
    print(f"NPV проекта: {npv/1e6:.2f} млн руб.")
    print(f"IRR проекта: {irr:.2%}")
    print(f"Ставка дисконтирования: {project.discount_rate:.2%}")
    
    # Визуализация
    project.plot_analysis()



import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D

class SpiralLifeCycle:
    def __init__(self, project_name="ЖК 'Ясное'"):
        self.project_name = project_name
        
    def create_spiral_structure(self, num_phases=5, num_cycles=3):
        """Создание спиральной структуры жизненного цикла"""
        
        fig = plt.figure(figsize=(16, 12))
        
        # 1. 3D Спиральная визуализация
        ax1 = fig.add_subplot(221, projection='3d')
        self.plot_3d_spiral(ax1, num_phases, num_cycles)
        ax1.set_title("3D Спиральная модель жизненного цикла")
        ax1.set_xlabel("Время")
        ax1.set_ylabel("Качество")
        ax1.set_zlabel("Стоимость")
        ax1.view_init(elev=25, azim=45)  # Фиксированный угол
        
        # 2. 2D проекция спирали
        ax2 = plt.subplot(222)
        self.plot_2d_spiral(ax2, num_phases, num_cycles)
        ax2.set_title("2D проекция спирали")
        ax2.set_xlabel("Время / Риск")
        ax2.set_ylabel("Стоимость / Качество")
        
        # 3. Гант-диаграма фаз
        ax3 = plt.subplot(223)
        self.plot_gantt_chart(ax3, num_phases, num_cycles)
        ax3.set_title("Гант-диаграмма фаз проекта")
        ax3.set_xlabel("Время, мес.")
        ax3.set_ylabel("Фазы проекта")
        
        # 4. Радар-диаграмма показателей по циклам
        ax4 = plt.subplot(224, projection='polar')
        self.plot_radar_chart(ax4, num_phases, num_cycles)
        ax4.set_title("Распределение ресурсов по фазам")
        
        plt.suptitle(f"Спиральная модель жизненного цикла: {self.project_name}", 
                    fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.show()
        
        # Отдельная фигура для детального анализа
        fig2 = plt.figure(figsize=(14, 10))
        
        # 5. Динамика показателей по спирали
        ax5 = plt.subplot(111)
        self.plot_spiral_metrics(ax5, num_phases, num_cycles)
        ax5.set_title("Динамика ключевых показателей по спирали")
        ax5.set_xlabel("Итерация спирали")
        ax5.set_ylabel("Значение показателя")
        
        plt.tight_layout()
        plt.show()
    
    def plot_3d_spiral(self, ax, num_phases=5, num_cycles=3):
        """3D визуализация спирали"""
        
        # Параметры спирали
        t = np.linspace(0, num_cycles * 2 * np.pi, 500)
        
        # Основная спираль (время-качество-стоимость)
        radius = 1 + 0.5 * t / (2 * np.pi)  # Радиус увеличивается с каждой итерацией
        x = radius * np.cos(t)  # Время/Риск
        y = radius * np.sin(t)  # Качество
        z = 0.5 * t / (2 * np.pi)  # Стоимость нарастает
        
        # Отрисовка спирали
        ax.plot(x, y, z, 'b-', linewidth=2, alpha=0.7, label='Основная спираль')
        
        # Вертикальные линии для фаз
        for cycle in range(num_cycles):
            for phase in range(num_phases):
                angle = 2 * np.pi * (cycle + phase/num_phases)
                r = 1 + 0.5 * (cycle + phase/num_phases)
                x_point = r * np.cos(angle)
                y_point = r * np.sin(angle)
                z_point = 0.5 * (cycle + phase/num_phases)
                
                # Вертикальная линия к плоскости
                ax.plot([x_point, x_point], [y_point, y_point], 
                       [0, z_point], 'gray', alpha=0.3, linewidth=0.5)
                
                # Точка на спирали
                color = cm.plasma(phase/num_phases)
                ax.scatter(x_point, y_point, z_point, 
                          color=color, s=100, alpha=0.8,
                          label=f'Фаза {phase+1}' if cycle==0 and phase==0 else "")
        
        # Сфера в центре (начало проекта)
        u = np.linspace(0, 2 * np.pi, 30)
        v = np.linspace(0, np.pi, 30)
        x_sphere = 0.3 * np.outer(np.cos(u), np.sin(v))
        y_sphere = 0.3 * np.outer(np.sin(u), np.sin(v))
        z_sphere = 0.3 * np.outer(np.ones(np.size(u)), np.cos(v))
        
        ax.plot_surface(x_sphere, y_sphere, z_sphere, 
                       color='red', alpha=0.3, edgecolor='none')
        
        # Подписи для осей
        ax.text2D(0.05, 0.95, 'Цикл 1 → Цикл 2 → Цикл 3', 
                 transform=ax.transAxes, fontsize=10,
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        ax.legend(loc='upper left', fontsize=8)
        ax.grid(True, alpha=0.3)
    
    def plot_2d_spiral(self, ax, num_phases=5, num_cycles=3):
        """2D проекция спирали"""
        
        # Создаем спираль с увеличенным радиусом
        theta = np.linspace(0, num_cycles * 2 * np.pi, 500)
        r = 1 + 0.8 * theta / (2 * np.pi)
        
        # Декартовы координаты
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        
        # Отрисовка спирали
        ax.plot(x, y, 'b-', linewidth=2, alpha=0.6)
        
        # Разметка циклов и фаз
        colors = plt.cm.viridis(np.linspace(0, 1, num_phases))
        
        for cycle in range(num_cycles):
            for phase in range(num_phases):
                angle = 2 * np.pi * (cycle + phase/num_phases)
                radius = 1 + 0.8 * (cycle + phase/num_phases)
                x_point = radius * np.cos(angle)
                y_point = radius * np.sin(angle)
                
                # Точка фазы
                ax.scatter(x_point, y_point, color=colors[phase], s=100, alpha=0.8)
                
                # Текст фазы
                phase_names = ['Анализ', 'Проектирование', 'Реализация', 'Тестирование', 'Внедрение']
                if phase < len(phase_names):
                    label = f'{phase_names[phase]}\nЦикл {cycle+1}'
                    ax.text(x_point * 1.1, y_point * 1.1, label, 
                           fontsize=8, ha='center', va='center',
                           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        # Круги для обозначения циклов
        for cycle in range(1, num_cycles + 1):
            circle_radius = 1 + 0.8 * (cycle - 0.5)
            circle = plt.Circle((0, 0), circle_radius, 
                               fill=False, linestyle='--', 
                               alpha=0.3, linewidth=1)
            ax.add_patch(circle)
            
            # Подпись цикла
            ax.text(0, circle_radius, f'Цикл {cycle}', 
                   fontsize=10, ha='center', va='bottom')
        
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_xlim(-5, 5)
        ax.set_ylim(-5, 5)
    
    def plot_gantt_chart(self, ax, num_phases=5, num_cycles=3):
        """Гант-диаграмма фаз проекта"""
        
        phase_names = [
            'Анализ требований',
            'Проектирование',
            'Разработка',
            'Тестирование',
            'Внедрение и поддержка'
        ]
        
        # Параметры фаз для каждого цикла
        colors = plt.cm.plasma(np.linspace(0, 1, num_cycles))
        
        y_pos = np.arange(len(phase_names) * num_cycles)
        
        # Создаем задачи для каждой фазы в каждом цикле
        tasks = []
        for cycle in range(num_cycles):
            for phase_idx, phase in enumerate(phase_names):
                # Длительность фазы увеличивается с каждым циклом
                duration = 2 + cycle * 1.5  # месяцев
                start = cycle * 15 + phase_idx * 2.5
                tasks.append({
                    'phase': f'{phase} (Ц{cycle+1})',
                    'start': start,
                    'duration': duration,
                    'color': colors[cycle]
                })
        
        # Отрисовка полос Ганта
        for i, task in enumerate(tasks):
            ax.barh(i, task['duration'], left=task['start'], 
                   color=task['color'], alpha=0.7, edgecolor='black')
            
            # Добавляем текст внутри полосы
            if task['duration'] > 3:
                ax.text(task['start'] + task['duration']/2, i,
                       f'{task["duration"]} мес.', 
                       va='center', ha='center', color='white',
                       fontweight='bold', fontsize=8)
        
        ax.set_yticks(range(len(tasks)))
        ax.set_yticklabels([t['phase'] for t in tasks])
        ax.set_xlabel('Время, месяцы')
        ax.set_title('Гант-диаграмма спиральных итераций')
        ax.grid(True, alpha=0.3, axis='x')
        
        # Легенда для циклов
        from matplotlib.patches import Patch
        legend_elements = [Patch(facecolor=colors[i], 
                                label=f'Цикл {i+1}') 
                          for i in range(num_cycles)]
        ax.legend(handles=legend_elements, loc='upper right')
    
    def plot_radar_chart(self, ax, num_phases=5, num_cycles=3):
        """Радар-диаграмма распределения ресурсов"""
        
        # Категории для радар1
        categories = ['Бюджет', 'Время', 'Риски', 'Качество', 'Гибкость', 'Удовлетворенность']
        num_vars = len(categories)
        
        # Углы для каждой категории
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        angles += angles[:1]  # Замыкаем круг
        
        # Значения для каждого цикла
        values_cycle1 = [0.7, 0.6, 0.8, 0.5, 0.9, 0.6]  # Первый цикл
        values_cycle2 = [0.8, 0.7, 0.7, 0.7, 0.8, 0.7]  # Второй цикл
        values_cycle3 = [0.9, 0.8, 0.6, 0.8, 0.7, 0.9]  # Третий цикл
        
        # Замыкаем значения
        values_cycle1 += values_cycle1[:1]
        values_cycle2 += values_cycle2[:1]
        values_cycle3 += values_cycle3[:1]
        
        # Рисуем оси
        ax.set_theta_offset(np.pi / 2)
        ax.set_theta_direction(-1)
        
        # Рисуем линии для каждой категории
        ax.plot(angles, values_cycle1, 'o-', linewidth=2, 
               label='Цикл 1', color='blue', alpha=0.7)
        ax.plot(angles, values_cycle2, 'o-', linewidth=2, 
               label='Цикл 2', color='green', alpha=0.7)
        ax.plot(angles, values_cycle3, 'o-', linewidth=2, 
               label='Цикл 3', color='red', alpha=0.7)
        
        # Заливка областей
        ax.fill(angles, values_cycle1, color='blue', alpha=0.1)
        ax.fill(angles, values_cycle2, color='green', alpha=0.1)
        ax.fill(angles, values_cycle3, color='red', alpha=0.1)
        
        # Настройки осей
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, fontsize=9)
        ax.set_ylim(0, 1)
        ax.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_yticklabels(['0.2', '0.4', '0.6', '0.8', '1.0'], fontsize=8)
        
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        ax.grid(True, alpha=0.3)
    
    def plot_spiral_metrics(self, ax, num_phases=5, num_cycles=3):
        """Динамика ключевых показателей по спирали"""
        
        iterations = list(range(1, num_phases * num_cycles + 1))
        
        # Генерируем данные для показателей
        np.random.seed(42)
        
        # Показатели (нормализованные 0-1)
        budget = np.linspace(0.7, 0.9, len(iterations)) + np.random.normal(0, 0.05, len(iterations))
        quality = np.linspace(0.5, 0.95, len(iterations)) + np.random.normal(0, 0.03, len(iterations))
        risk = np.linspace(0.8, 0.3, len(iterations)) + np.random.normal(0, 0.05, len(iterations))
        time = np.linspace(0.6, 0.85, len(iterations)) + np.random.normal(0, 0.04, len(iterations))
        
        # Ограничиваем значения 0-1
        budget = np.clip(budget, 0, 1)
        quality = np.clip(quality, 0, 1)
        risk = np.clip(risk, 0, 1)
        time = np.clip(time, 0, 1)
        
        # Линии для каждого показателя
        ax.plot(iterations, budget, 'o-', linewidth=2, markersize=6, 
               label='Бюджетная эффективность', color='blue')
        ax.plot(iterations, quality, 's-', linewidth=2, markersize=6,
               label='Качество', color='green')
        ax.plot(iterations, risk, '^-', linewidth=2, markersize=6,
               label='Управление рисками', color='red')
        ax.plot(iterations, time, 'd-', linewidth=2, markersize=6,
               label='Соблюдение сроков', color='orange')
        
        # Разметка циклов
        for cycle in range(num_cycles):
            start_iter = cycle * num_phases + 1
            end_iter = (cycle + 1) * num_phases
            ax.axvspan(start_iter - 0.5, end_iter + 0.5, 
                      alpha=0.1, color='gray')
            ax.text((start_iter + end_iter) / 2, 1.02, f'Цикл {cycle+1}',
                   ha='center', va='bottom', fontsize=10,
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7))
        
        # Линия тренда для общего прогресса
        progress = (budget + quality + (1-risk) + time) / 4
        ax.plot(iterations, progress, 'k--', linewidth=3, alpha=0.5,
               label='Общий прогресс')
        
        ax.set_xlabel('Итерация спирали (фаза × цикл)')
        ax.set_ylabel('Нормализованный показатель (0-1)')
        ax.set_ylim(0, 1.1)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper left', bbox_to_anchor=(1.05, 1))
        ax.set_xticks(iterations)
        
        # Добавляем заголовки фаз
        phase_names = ['Анализ', 'Проектир.', 'Разработка', 'Тестир.', 'Внедрение']
        for i, iter_num in enumerate(iterations):
            phase_idx = (iter_num - 1) % num_phases
            if phase_idx < len(phase_names):
                ax.text(iter_num, -0.08, phase_names[phase_idx],
                       rotation=45, ha='right', va='top', fontsize=8)

# Создание спиральной структуры
if __name__ == "__main__":
    print("Спиральная модель жизненного цикла для строительного проекта")
    print("=" * 60)
    
    # Инициализация модели
    spiral_model = SpiralLifeCycle("ЖК 'Ясное'")
    
    # Параметры спирали
    num_phases = 5  # Количество фаз в каждом цикле
    num_cycles = 3  # Количество полных циклов
    
    print(f"Модель: {num_cycles} цикла по {num_phases} фаз")
    print("Фазы каждого цикла: Анализ → Проектирование → Реализация → Тестирование → Внедрение")
    print("\nПреимущества спиральной модели:")
    print("1. Постепенное наращивание функциональности")
    print("2. Раннее выявление и устранение рисков")
    print("3. Гибкость к изменениям требований")
    print("4. Постоянное улучшение качества")
    
    # Визуализация
    spiral_model.create_spiral_structure(num_phases, num_cycles)