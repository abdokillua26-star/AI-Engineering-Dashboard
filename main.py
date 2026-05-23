import sys
import os
import subprocess
import json
from datetime import datetime

# --- التحقق التلقائي الذكي للمكتبات لضمان التشغيل بنسبة 100% ---
try:
    import customtkinter as ctk
    import tkinter as tk
    from tkinter import messagebox
    import matplotlib
    matplotlib.use('TkAgg')
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
except ModuleNotFoundError:
    print("⏳ جاري تهيئة بيئتك البرمجية وتثبيت الحزم الناقصة... برجاء الانتظار ثواني...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib", "customtkinter", "pillow"])
    print("✅ تم التثبيت! أعد تشغيل البرنامج الآن.")
    sys.exit()

# ضبط ثيم الألوان والرسومات البيانية الداكنة (Cyberpunk Dark Mode)
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")
plt.style.use('dark_background')

class UltimateAIDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("ROAD TO AI ENGINEERING - ULTIMATE DASHBOARD")
        self.geometry("1300x850")
        self.minsize(1250, 800)
        
        self.db_file = "tasks.json"
        self.load_data()

        # حساب العداد التنازلي التلقائي للامتحان (4 يونيو 2026)
        exam_date = datetime(2026, 6, 4)
        today = datetime.now()
        self.days_left = max((exam_date - today).days, 0)

        # متغيرات مؤقت البومودورو والتركيز
        self.timer_running = False
        self.current_time_seconds = 25 * 60
        self.timer_id = None

        self.setup_ui()

    def setup_ui(self):
        self.task_vars = {}

        # تقسيم الشاشة الرئيسي
        self.grid_columnconfigure(0, weight=3) # الأيام السبعة والجدول
        self.grid_columnconfigure(1, weight=1) # العداد، البومودورو، الصحة، والمخطط
        self.grid_rowconfigure(0, weight=1)

        # =========================================================
        # 📅 الجزء الأيمن: البوستر الكامل للأيام السبعة والمواد الدراسية
        # =========================================================
        self.right_scroll = ctk.CTkScrollableFrame(self, fg_color="#0A192F", label_text="🚀 ROAD TO AI ENGINEERING - STUDY PLAN", label_font=("Segoe UI", 16, "bold"), label_text_color="#64FFDA")
        self.right_scroll.grid(row=0, column=0, padx=12, pady=12, sticky="nsew")

        # المقولة التحفيزية العليا
        quote_frame = ctk.CTkFrame(self.right_scroll, fg_color="#112240", corner_radius=8)
        quote_frame.pack(fill="x", padx=10, pady=5)
        ctk.CTkLabel(quote_frame, text="“Every solved problem is one step closer. الانضباط يصنع المستقبل.”", font=("Segoe UI", 12, "italic"), text_color="#E2E8F0").pack(pady=8)

        self.grid_container = ctk.CTkFrame(self.right_scroll, fg_color="transparent")
        self.grid_container.pack(fill="both", expand=True, padx=5, pady=5)

        self.render_schedule_cards()

        bottom_info_frame = ctk.CTkFrame(self.right_scroll, fg_color="#112240", corner_radius=10)
        bottom_info_frame.pack(fill="x", padx=10, pady=15)
        laws_lbl = ctk.CTkLabel(bottom_info_frame, text="💡 قوانينك الذهبية: الفهم أولاً ثم السرعة | الثبات أهم من المثالية | كشكول الأخطاء هو مرجعك الرئيسي | نافس نفسك فقط!", 
                                font=("Segoe UI", 11, "bold"), text_color="#64FFDA", justify="center", wraplength=750)
        laws_lbl.pack(pady=12, padx=10)

        # =========================================================
        # 🔵 الجزء الأيسر: العداد، التحكم بالبومودورو، الصحة والمخطط
        # =========================================================
        self.left_frame = ctk.CTkFrame(self, fg_color="#112240", width=340)
        self.left_frame.grid(row=0, column=1, padx=12, pady=12, sticky="nsew")
        self.left_frame.grid_propagate(False)

        # 1. العداد التنازلي التفاعلي المضيء
        countdown_card = ctk.CTkFrame(self.left_frame, fg_color="#172A45", corner_radius=10, border_width=1, border_color="#FF4C60")
        countdown_card.pack(fill="x", padx=15, pady=10)
        self.days_num = ctk.CTkLabel(countdown_card, text=f"{self.days_left}", font=("Segoe UI", 36, "bold"), text_color="#FF4C60")
        self.days_num.pack(pady=2)
        days_txt = ctk.CTkLabel(countdown_card, text="Days Left to Exam (4/6/2026)", font=("Segoe UI", 11, "bold"), text_color="#E2E8F0")
        days_txt.pack(pady=2)

        # 2. شريط نسبة التقدم العام للأسبوع الحالي
        self.prog_lbl = ctk.CTkLabel(self.left_frame, text="نسبة الإنجاز الأسبوعي: 0%", font=("Segoe UI", 11, "bold"))
        self.prog_lbl.pack(pady=4)
        self.prog_bar = ctk.CTkProgressBar(self.left_frame, progress_color="#64FFDA", width=260)
        self.prog_bar.pack(pady=4)

        # 3. بومودورو تايمر لتخصيص وإدارة الجلسات الدراسية
        pomo_card = ctk.CTkFrame(self.left_frame, fg_color="#172A45", corner_radius=10)
        pomo_card.pack(fill="x", padx=15, pady=10)
        ctk.CTkLabel(pomo_card, text="⏱️ مؤقت البومودورو والتركيز", font=("Segoe UI", 12, "bold"), text_color="#64FFDA").pack(pady=4)
        
        time_set_frame = ctk.CTkFrame(pomo_card, fg_color="transparent")
        time_set_frame.pack(pady=2)
        self.focus_entry = ctk.CTkEntry(time_set_frame, width=45, font=("Segoe UI", 11))
        self.focus_entry.insert(0, "25")
        self.focus_entry.pack(side="left", padx=2)
        ctk.CTkLabel(time_set_frame, text="تركيز", font=("Segoe UI", 10)).pack(side="left", padx=2)
        
        self.break_entry = ctk.CTkEntry(time_set_frame, width=45, font=("Segoe UI", 11))
        self.break_entry.insert(0, "5")
        self.break_entry.pack(side="left", padx=2)
        ctk.CTkLabel(time_set_frame, text="راحة", font=("Segoe UI", 10)).pack(side="left", padx=2)
        
        btn_apply = ctk.CTkButton(time_set_frame, text="ضبط", width=40, height=22, font=("Segoe UI", 10), command=self.apply_timer_settings)
        btn_apply.pack(side="left", padx=4)

        self.timer_label = ctk.CTkLabel(pomo_card, text="25:00", font=("Segoe UI", 34, "bold"), text_color="#64FFDA")
        self.timer_label.pack(pady=4)

        btn_set = ctk.CTkFrame(pomo_card, fg_color="transparent")
        btn_set.pack(pady=4)
        ctk.CTkButton(btn_set, text="ابدأ", width=65, height=25, fg_color="#22C55E", font=("Segoe UI", 11, "bold"), command=self.start_timer).grid(row=0, column=0, padx=2)
        ctk.CTkButton(btn_set, text="إيقاف", width=65, height=25, fg_color="#EAB308", font=("Segoe UI", 11, "bold"), command=self.pause_timer).grid(row=0, column=1, padx=2)
        ctk.CTkButton(btn_set, text="إعادة", width=65, height=25, fg_color="#EF4444", font=("Segoe UI", 11, "bold"), command=self.reset_timer).grid(row=0, column=2, padx=2)

        # 4. لوحة تتبع الصحة والمزاج اليومي (تم إصلاح أماكن السيلكت بالكامل هنا 🔥)
        health_card = ctk.CTkFrame(self.left_frame, fg_color="#172A45", corner_radius=10)
        health_card.pack(fill="x", padx=15, pady=10)
        ctk.CTkLabel(health_card, text="🧠 تتبع الصحة والمزاج اليومي", font=("Segoe UI", 12, "bold"), text_color="#64FFDA").pack(pady=6)
        
        for h_key, h_text in [("water", "💧 شرب ماء كافي"), ("sleep", "🌙 نوم عميق ومنظم"), ("focus", "⚡ تركيز عالي واستمرارية")]:
            # إنشاء سطر مستقل لكل خيار صحي لضبط المحاذاة بشكل مثالي
            row_frame = ctk.CTkFrame(health_card, fg_color="transparent")
            row_frame.pack(fill="x", padx=15, pady=3)
            
            var = tk.BooleanVar(value=self.user_data["health"].get(h_key, False))
            
            # وضع المربع في أقصى اليسار
            cb = ctk.CTkCheckBox(row_frame, text="", width=20, variable=var, command=lambda k=h_key, v=var: self.on_health_changed(k, v))
            cb.pack(side="left")
            
            # وضع النص في أقصى اليمين موازٍ له
            lbl = ctk.CTkLabel(row_frame, text=h_text, font=("Segoe UI", 11), justify="right", anchor="e")
            lbl.pack(side="right", fill="x", expand=True)

        # 5. حاوية المخطط البياني المباشر للأداء
        self.chart_container = ctk.CTkFrame(self.left_frame, fg_color="#172A45", corner_radius=10)
        self.chart_container.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.update_global_progress()
        self.render_live_chart()

    def render_schedule_cards(self):
        # مسح الكروت الحالية لإعادة بنائها عند التعديل والتحديث الديناميكي
        for w in self.grid_container.winfo_children():
            w.destroy()
            
        self.task_vars = {}
        r, c = 0, 0
        
        for index, item in enumerate(self.user_data["schedule"]):
            day_title_text = item["day"]
            day_card = ctk.CTkFrame(self.grid_container, fg_color=item["color"], border_width=1, border_color="#334155", corner_radius=10)
            day_card.grid(row=r, column=c, padx=8, pady=8, sticky="nsew")
            
            # رأس الكارت: زر التعديل المرن + اسم اليوم والمادة المخصصة له
            title_frame = ctk.CTkFrame(day_card, fg_color="transparent")
            title_frame.pack(fill="x", padx=10, pady=6)
            
            btn_edit = ctk.CTkButton(title_frame, text="⚙️ تعديل الجدول", font=("Segoe UI", 10), width=80, height=20, fg_color="#1E293B", border_width=1, border_color="#64FFDA", command=lambda idx=index: self.open_edit_dialog(idx))
            btn_edit.pack(side="left")
            
            day_title = ctk.CTkLabel(title_frame, text=day_title_text, font=("Segoe UI", 12, "bold"), text_color="#64FFDA", justify="right")
            day_title.pack(side="right", padx=5)
            
            self.task_vars[index] = []
            
            # عرض المهام الرئيسية (مربع الاختيار ثابت ومحاذى لليسار تماماً)
            if item["tasks"]:
                for t_text in item["tasks"]:
                    is_done = self.user_data["tasks_state"].get(f"{index}_{t_text}", False)
                    var = tk.BooleanVar(value=is_done)
                    self.task_vars[index].append((t_text, var))
                    
                    cb_frame = ctk.CTkFrame(day_card, fg_color="transparent")
                    cb_frame.pack(fill="x", padx=15, pady=2)
                    
                    cb = ctk.CTkCheckBox(cb_frame, text="", width=20, variable=var, command=lambda idx=index, t=t_text: self.on_check_changed(idx, t))
                    cb.pack(side="left")
                    lbl = ctk.CTkLabel(cb_frame, text=t_text, font=("Segoe UI", 11), justify="right", anchor="e")
                    lbl.pack(side="right", fill="x", expand=True)
                
            # عنوان فرعي للواجبات والتطبيقات المقالية
            lbl_sep = ctk.CTkLabel(day_card, text="📝 الواجب والتطبيق المقالي:", font=("Segoe UI", 10, "italic"), text_color="#94A3B8")
            lbl_sep.pack(pady=3, anchor="e", padx=15)
            
            # عرض الواجبات والتطبيقات (مربع الاختيار ثابت ومحاذى لليسار تماماً)
            if item["apps"]:
                for a_text in item["apps"]:
                    is_done = self.user_data["tasks_state"].get(f"{index}_{a_text}", False)
                    var = tk.BooleanVar(value=is_done)
                    self.task_vars[index].append((a_text, var))
                    
                    cb_frame = ctk.CTkFrame(day_card, fg_color="transparent")
                    cb_frame.pack(fill="x", padx=15, pady=2)
                    
                    cb = ctk.CTkCheckBox(cb_frame, text="", width=20, variable=var, command=lambda idx=index, t=a_text: self.on_check_changed(idx, t))
                    cb.pack(side="left")
                    lbl = ctk.CTkLabel(cb_frame, text=a_text, font=("Segoe UI", 10), text_color="#CBD5E1", justify="right", anchor="e")
                    lbl.pack(side="right", fill="x", expand=True)

            c += 1
            if c > 1:
                c = 0
                r += 1
                
        for i in range(2): 
            self.grid_container.grid_columnconfigure(i, weight=1)

    # نافذة منبثقة لتعديل اسم المادة والمهام بحرية كاملة
    def open_edit_dialog(self, index):
        dialog = ctk.CTkToplevel(self)
        dialog.title("إعداد وتعديل اليوم الدراسي")
        dialog.geometry("550x650")
        dialog.transient(self)
        dialog.grab_set()
        
        day_data = self.user_data["schedule"][index]
        
        ctk.CTkLabel(dialog, text="✏️ تخصيص وإعادة صياغة الخطة", font=("Segoe UI", 14, "bold"), text_color="#64FFDA").pack(pady=10)
        
        # حقل تعديل اسم اليوم والمادة
        ctk.CTkLabel(dialog, text="اسم اليوم والمادة الدراسية (مثال: السبت - الفيزياء الشاملة):", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=2)
        title_entry = ctk.CTkEntry(dialog, width=500, font=("Segoe UI", 12))
        title_entry.pack(padx=20, pady=5)
        title_entry.insert(0, day_data["day"])
        
        # حقل المهام الأساسية
        ctk.CTkLabel(dialog, text="المهام والمذاكرة الرئيسية (كل مهمة في سطر منفصل):", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=2)
        tasks_textbox = ctk.CTkTextbox(dialog, height=140, width=500, font=("Segoe UI", 12))
        tasks_textbox.pack(padx=20, pady=5)
        tasks_textbox.insert("1.0", "\n".join(day_data["tasks"]))
        
        # حقل الواجب والتطبيق
        ctk.CTkLabel(dialog, text="الواجبات والتطبيقات المقالية (كل تطبيق في سطر منفصل):", font=("Segoe UI", 11)).pack(anchor="w", padx=20, pady=2)
        apps_textbox = ctk.CTkTextbox(dialog, height=140, width=500, font=("Segoe UI", 12))
        apps_textbox.pack(padx=20, pady=5)
        apps_textbox.insert("1.0", "\n".join(day_data["apps"]))
        
        def save_changes():
            new_title = title_entry.get().strip()
            if not new_title:
                messagebox.showerror("خطأ", "يجب إدخال اسم لليوم أو المادة الدراسية!")
                return
                
            raw_tasks = tasks_textbox.get("1.0", "end-1c").split("\n")
            raw_apps = apps_textbox.get("1.0", "end-1c").split("\n")
            
            day_data["day"] = new_title
            day_data["tasks"] = [t.strip() for t in raw_tasks if t.strip()]
            day_data["apps"] = [a.strip() for a in raw_apps if a.strip()]
            
            self.save_data()
            self.render_schedule_cards()
            self.update_global_progress()
            self.render_live_chart()
            dialog.destroy()
            messagebox.showinfo("تم التحديث بنجاح", "✅ تم حفظ التعديلات الجديدة وتحديث لوحة التحكم فوراً!")

        btn_save = ctk.CTkButton(dialog, text="💾 حفظ وتحديث اللوحة المباشرة", font=("Segoe UI", 12, "bold"), fg_color="#22C55E", hover_color="#16A34A", command=save_changes)
        btn_save.pack(pady=15)

    # =========================================================
    # ⚙️ المنطق البرمجي وحفظ البيانات التلقائي (Logic)
    # =========================================================
    def load_data(self):
        default_schedule = [
            {
                "day": "السبت - اللغة العربية والنحو الشامل", "color": "#1E293B",
                "tasks": ["مراجعة نص / قراءة", "درس نحو", "قطعة نحو شاملة"],
                "apps": ["20 سؤال اختيار من متعدد", "5 أسئلة مقالية (مظاهر الجمال والتحليل)", "15 جملة مشمشات", "قطعة نحو كاملة من المحافظات"]
            },
            {
                "day": "الأحد - العلوم (فيزياء - كيمياء - وراثة)", "color": "#0F172A",
                "tasks": ["مراجعة درس واحد", "كتابة ملخص القوانين / المعادلات"],
                "apps": ["معادلات كيمياء 3 مرات", "20 سؤال علل / ماذا يحدث", "15 سؤال أكمل واختر", "25 مسألة فيزياء أو وراثة"]
            },
            {
                "day": "الإثنين - الرياضيات (جبر وإحصاء)", "color": "#1E293B",
                "tasks": ["مراجعة فكرة / جزئية", "التركيز على الخطوات"],
                "apps": ["حل 20 مسألة بالخطوات النموذجية", "ركز على التحليل بالتقسيم", "إخراج العامل المشترك", "أساس الكسور الجبرية"]
            },
            {
                "day": "الثلاثاء - الدراسات الاجتماعية", "color": "#0F172A",
                "tasks": ["درس جغرافيا (دولة / موضوع)", "درس تاريخ"],
                "apps": ["جغرافيا: حل 25 سؤال", "التطبيق على الخريطة (10 دقائق)", "تاريخ: خط زمني + حل 25 سؤال"]
            },
            {
                "day": "الأربعاء - اللغة الإنجليزية", "color": "#1E293B",
                "tasks": ["مراجعة وحدة (Unit)", "تلخيص Grammar + كلمات"],
                "apps": ["40 سؤال Choose", "15 سؤال Correct/Rewrite", "حل محادثة كاملة", "كتابة Paragraph / Email"]
            },
            {
                "day": "الخميس - الرياضيات (هندسة الدائرة)", "color": "#0F172A",
                "tasks": ["مراجعة نظريات ونتائج هندسية", "حل البراهين"],
                "apps": ["تلخيص المفاهيم والنظريات", "حل 20 مسألة برهان كاملة", "برهان منظم (بما أن - إذن)"]
            },
            {
                "day": "الجمعة - المحاكاة والتقييم الشامل + الدين", "color": "#1E293B",
                "tasks": ["حل امتحان دين كامل", "امتحانين من المحافظات تحت مؤقت زمني"],
                "apps": ["حل امتحانين كاملين من المحافظات لمادتين", "تحديث كشكول الأخطاء لنقل أي سؤال أخطأت فيه"]
            }
        ]

        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, "r", encoding="utf-8") as f:
                    self.user_data = json.load(f)
            except:
                self.user_data = {}
        else:
            self.user_data = {}

        if "schedule" not in self.user_data: self.user_data["schedule"] = default_schedule
        if "tasks_state" not in self.user_data: self.user_data["tasks_state"] = {}
        if "health" not in self.user_data: self.user_data["health"] = {}

    def save_data(self):
        with open(self.db_file, "w", encoding="utf-8") as f:
            json.dump(self.user_data, f, ensure_ascii=False, indent=4)

    def on_check_changed(self, index, task_text):
        for t_txt, var in self.task_vars[index]:
            if t_txt == task_text:
                self.user_data["tasks_state"][f"{index}_{task_text}"] = var.get()
                break
        self.save_data()
        self.update_global_progress()
        self.render_live_chart()

    def on_health_changed(self, key, var):
        self.user_data["health"][key] = var.get()
        self.save_data()

    def update_global_progress(self):
        total = 0
        done = 0
        for idx in self.task_vars:
            for t_txt, var in self.task_vars[idx]:
                total += 1
                if var.get(): done += 1
        
        ratio = (done / total) if total > 0 else 0
        self.prog_bar.set(ratio)
        self.prog_lbl.configure(text=f"نسبة الإنجاز الأسبوعي: {int(ratio * 100)}%")

    def apply_timer_settings(self):
        try:
            mins = int(self.focus_entry.get().strip())
            self.current_time_seconds = mins * 60
            self.timer_label.configure(text=f"{mins:02d}:00")
        except:
            pass

    def start_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.run_countdown()

    def pause_timer(self):
        self.timer_running = False
        if self.timer_id: self.after_cancel(self.timer_id)

    def reset_timer(self):
        self.pause_timer()
        self.apply_timer_settings()

    def run_countdown(self):
        if self.timer_running and self.current_time_seconds > 0:
            self.current_time_seconds -= 1
            m, s = self.current_time_seconds // 60, self.current_time_seconds % 60
            self.timer_label.configure(text=f"{m:02d}:{s:02d}")
            self.timer_id = self.after(1000, self.run_countdown)
        elif self.current_time_seconds == 0:
            self.timer_running = False
            self.timer_label.configure(text="🎉 انتهت الجلسة!")

    def render_live_chart(self):
        for w in self.chart_container.winfo_children(): w.destroy()

        days_axis_labels = []
        completion_scores = []

        for idx, item in enumerate(self.user_data["schedule"]):
            short_name = item["day"].split(" ")[0].split("-")[0]
            days_axis_labels.append(short_name)
            
            if idx in self.task_vars:
                items = self.task_vars[idx]
                total_i = len(items)
                done_i = sum(1 for t_txt, var in items if var.get())
                completion_scores.append(done_i if total_i > 0 else 0)
            else:
                completion_scores.append(0)

        fig, ax = plt.subplots(figsize=(3, 2.2), dpi=100)
        fig.patch.set_facecolor('#172A45')
        ax.set_facecolor('#172A45')

        ax.bar(days_axis_labels[::-1], completion_scores[::-1], color='#64FFDA', width=0.4)
        ax.set_title("معدل الإنجاز لكل يوم", fontname="Segoe UI", fontsize=10, color="#E2E8F0")
        ax.tick_params(colors='#94A3B8', labelsize=8)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#334155')
        ax.spines['bottom'].set_color('#334155')

        canvas = FigureCanvasTkAgg(fig, master=self.chart_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)

if __name__ == "__main__":
    app = UltimateAIDashboard()
    app.mainloop()