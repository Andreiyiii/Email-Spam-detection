from customtkinter import *
from tkinter import Toplevel,Label
import pandas as pd
from algoritm_verificare import spam, spam_detector ,debug
from istoric import initialize_log_file, log_email, clear_log_file


initialize_log_file()

app = CTk()
app.geometry('1000x1000')
app.title('Detectare spam')
app.configure(fg_color="#2b2b2b")

def select_file():

    file_path = filedialog.askopenfilename(
        title="Selectează un fișier",
        filetypes=(("Text Files", "*.txt"), ("CSV Files", "*.csv"), ("All Files", "*.*"))
    )
    clear_log_file()
    if file_path:
        try:
            if file_path.endswith('.csv'):
                data = pd.read_csv(file_path)

                for _, row in data.iterrows():
                    email_text = row["text"]
                    is_spam = spam_detector.predict(email_text)
                    result = "spam" if is_spam else "not spam"

                    log_email(email_text, is_spam)

                Afisare.configure(text="Fișier CSV procesat cu succes!", text_color="green")

            elif file_path.endswith('.txt'):

                with open(file_path, 'r', encoding='utf-8') as file:
                    for linie in file:

                        linie_curata = linie.strip()

                        is_spam_result = spam(linie_curata)
                        log_email(linie_curata, is_spam_result)

                Afisare.configure(text="Fișier TXT procesat cu succes!", text_color="green")


            else:
                Afisare.configure(text="Fișierul selectat nu este un fișier valid (.txt sau .csv).", text_color="red")

            open_history()
            clear_log_file()

        except Exception as e:
            Afisare.configure(text=f"Eroare la procesarea fișierului:\n{e}", text_color="red")
def get_input():
    user_input = input_box.get("1.0","end").strip()
    if not user_input:
        Afisare.configure(text="Introduceți un text pentru verificare!", text_color="orange")
        return
    if user_input == "debug":
        # Get the top 5 spam words
        top_words = debug.get_top_spam_words(5)

        # Format the top words with their differences
        top_words_str = "\n".join([f"{word}: {difference}" for word, _, _, difference in top_words])

        # Get model accuracy
        accuracy = debug.model_accuracy()
        accuracy_str = f"\nAccuracy of the model: {accuracy * 100:.2f}%"

        # Update the label to display top words and accuracy
        Afisare.configure(text=f"Top 5 Spam Words:\n{top_words_str}{accuracy_str}", text_color="yellow")
        input_box.delete("1.0", "end")
        return

    else:
        is_spam_result = spam(user_input)
        log_email(user_input,is_spam_result)

        if is_spam_result==True:
            rezultat="Acesta este spam"
            Afisare.configure(text_color="red")
        else:
            rezultat="Acesta nu este spam"
            Afisare.configure(text_color="green")

    Afisare.configure(text=rezultat)
    input_box.delete("1.0", "end")

def open_history():
    data = pd.read_csv("email_log.csv")
    data.columns = data.columns.str.strip()

    # Creează o fereastră nouă mai mare
    history_window = Toplevel(app)
    history_window.title("Istoric Mesaje")
    history_window.geometry("1000x700")  # Dimensiune mai mare pentru o fereastră mai vizibilă
    history_window.configure(bg="#2b2b2b")

    title_label = CTkLabel(history_window, text="Istoric Mesaje", font=("Arial", 24, "bold"), text_color="white")
    title_label.pack(pady=30)  # Mai mult spațiu sus pentru un design echilibrat

    table_frame = CTkFrame(history_window, fg_color="#3d3d3d", corner_radius=10)
    table_frame.pack(fill="both", expand=True, padx=30, pady=30)

    scrollable_frame = CTkScrollableFrame(history_window, width=940, height=500, fg_color="#3d3d3d", corner_radius=10)
    scrollable_frame.pack(padx=30, pady=20, fill="both", expand=True)

    if not data.empty:
        # Creează antetul tabelului
        header_frame = CTkFrame(table_frame, fg_color="#1e90ff", corner_radius=10)
        header_frame.pack(fill="x", padx=5, pady=10)

        # Setăm dimensiuni fixe pentru fiecare coloană (inclusiv Subject)
        CTkLabel(header_frame, text="Date_Scanned", font=("Arial", 14, "bold"), text_color="white", width=220).pack(
            side="left", padx=10, pady=5)
        CTkLabel(header_frame, text="Spam", font=("Arial", 14, "bold"), text_color="white", width=140).pack(side="left",
                                                                                                            padx=10,
                                                                                                            pady=5)
        CTkLabel(header_frame, text="Subject", font=("Arial", 14, "bold"), text_color="white", width=500).pack(
            side="left", padx=10, pady=5)

        # Adaugă rânduri în tabel
        for index, row in data.iterrows():
            row_frame = CTkFrame(scrollable_frame, fg_color="#2b2b2b", corner_radius=5)
            row_frame.pack(fill="x", padx=5, pady=1)

            CTkLabel(row_frame, text=row["Date_Scanned"], font=("Arial", 12), text_color="light grey", anchor="w",
                     justify="left", width=220).pack(side="left", padx=10, pady=0)
            CTkLabel(row_frame, text=row["Spam"], font=("Arial", 12), text_color="light grey", anchor="w",
                     justify="left", width=140).pack(side="left", padx=35, pady=0)

            # Creează label pentru Subject
            subject_text = row["Subject"]
            if len(subject_text) > 7:
                truncated_text = subject_text[:7] + "..."
            else:
                truncated_text = subject_text
            subject_label = CTkLabel(row_frame, text=truncated_text, font=("Arial", 12), text_color="light grey",
                                     anchor="w", justify="left", width=500)
            subject_label.pack(side="left", padx=100, pady=0)

            # Adaugă tooltip pentru textul complet
            if len(subject_text) > 7:
                create_tooltip(subject_label, subject_text)
    else:
        no_data_label = CTkLabel(table_frame, text="Istoricul este gol.", font=("Arial", 16), text_color="light grey")
        no_data_label.pack(pady=20)

def create_tooltip(widget, text):
    tooltip = Toplevel(widget)
    tooltip.withdraw()  # Ascunde tooltip-ul inițial
    tooltip.overrideredirect(True)  # Elimină bordura ferestrei

    # Stilizare tooltip
    tooltip_label = Label(tooltip, text=text, background="#333333", foreground="white",
                          font=("Arial", 10), wraplength=400, justify="left", padx=5, pady=5)
    tooltip_label.pack()

    def show_tooltip(event):
        tooltip.geometry(f"+{event.x_root + 10}+{event.y_root + 10}")
        tooltip.deiconify()

    def hide_tooltip(event):
        tooltip.withdraw()

    widget.bind("<Enter>", show_tooltip)
    widget.bind("<Leave>", hide_tooltip)

def on_close():
    clear_log_file()
    app.destroy()


header = CTkLabel(app, text="Detector de Spam", font=("Arial", 24, "bold"), text_color="white")
header.pack(pady=30)

instructiuni = CTkLabel(app, text="Introduceți emailul pentru verificare:", font=("Arial", 16), text_color="light grey")
instructiuni.pack(pady=10)

input_box = CTkTextbox(app, width=600, height=160, corner_radius=10, fg_color="#3d3d3d", text_color="white", font=("Arial", 14))
input_box.pack(pady=20)

Afisare = CTkLabel(app, text="", font=("Arial", 18, "bold"))
Afisare.pack(pady=5)

file_button = CTkButton(app, text="Selectează Fișier", font=("Arial", 14, "bold"),
                        command=select_file, width=180, height=80, corner_radius=25,
                        fg_color="#e3d4a1", hover_color="#d1c392", text_color="white")
file_button.pack(pady=5)


buton = CTkFrame(app, fg_color="transparent")
buton.pack(pady=50)

check_button = CTkButton(buton, text="Verifică", font=("Arial", 16, "bold"),
                         command=get_input, width=180, height=50, corner_radius=25,
                         fg_color="#1e90ff", hover_color="#1c86ee")
check_button.pack(side="left", padx=30)

def quit_and_clear():
    clear_log_file()
    app.quit()

quit_button = CTkButton(buton, text="Ieșire", font=("Arial", 16, "bold"),
                        command=quit_and_clear, width=180, height=50, corner_radius=25,
                        fg_color="#d9534f", hover_color="#c9302c", text_color="white")
quit_button.pack(side="left", padx=30)


history_button = CTkButton(app, text="Istoric", font=("Arial", 14, "bold"),
                           command=open_history, width=120, height=50, corner_radius=25,
                           fg_color="#f0ad4e", hover_color="#eea236", text_color="white")
history_button.place(x=820, y=20)

app.protocol("WM_DELETE_WINDOW", on_close)

app.mainloop()


