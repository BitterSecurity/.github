"""Read-only native workspace dashboard.

The caller supplies the report and history loaders; this module never executes
project commands.  Loaders run off the Tk thread so slow checks do not freeze
navigation or window controls.
"""
import queue
import threading
import tkinter as tk
from tkinter import ttk


class Dashboard:
    def __init__(self, root, load, history):
        self.root = root
        self.load = load
        self.history = history
        self.results = queue.Queue()
        self.generation = 0
        self.report = None
        self.entries = []
        self.items = {}
        self.closed = False

        root.title('Workspace Quality')
        root.geometry('1050x680')
        root.minsize(680, 440)
        root.protocol('WM_DELETE_WINDOW', self.close)
        root.columnconfigure(0, weight=1)
        root.rowconfigure(1, weight=1)

        header = ttk.Frame(root, padding=(16, 14, 16, 10))
        header.grid(row=0, column=0, sticky='ew')
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text='Workspace Quality', font=('TkDefaultFont', 18, 'bold')).grid(row=0, column=0, sticky='w')
        self.summary = tk.StringVar(value='Loading workspace…')
        ttk.Label(header, textvariable=self.summary).grid(row=1, column=0, sticky='w', pady=(4, 0))
        ttk.Button(header, text='Refresh live', command=self.refresh).grid(row=0, column=1, rowspan=2, padx=(12, 0))

        body = ttk.Panedwindow(root, orient='horizontal')
        body.grid(row=1, column=0, sticky='nsew', padx=16, pady=(0, 10))
        left = ttk.Frame(body, padding=(0, 0, 12, 0))
        right = ttk.Frame(body)
        body.add(left, weight=2)
        body.add(right, weight=3)
        left.columnconfigure(0, weight=1)
        left.rowconfigure(3, weight=1)
        right.columnconfigure(0, weight=1)
        right.rowconfigure(1, weight=1)

        ttk.Label(left, text='Projects', font=('TkDefaultFont', 12, 'bold')).grid(row=0, column=0, sticky='w')
        self.filter = tk.StringVar()
        search = ttk.Entry(left, textvariable=self.filter)
        search.grid(row=1, column=0, sticky='ew', pady=(8, 3))
        ttk.Label(left, text='Filter by project, checkout or tool status').grid(row=2, column=0, sticky='w', pady=(0, 8))
        table_frame = ttk.Frame(left)
        table_frame.grid(row=3, column=0, sticky='nsew')
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)
        self.table = ttk.Treeview(table_frame, columns=('checkout', 'tools'), show='tree headings', selectmode='browse')
        self.table.heading('#0', text='Project')
        self.table.heading('checkout', text='Checkout')
        self.table.heading('tools', text='Tools')
        self.table.column('#0', width=140, minwidth=80)
        self.table.column('checkout', width=110, minwidth=70)
        self.table.column('tools', width=85, minwidth=60)
        self.table.grid(row=0, column=0, sticky='nsew')
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.table.yview)
        scrollbar.grid(row=0, column=1, sticky='ns')
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.bind('<<TreeviewSelect>>', self.show_selection)
        self.filter.trace_add('write', self.filter_projects)

        ttk.Label(right, text='Project details', font=('TkDefaultFont', 12, 'bold')).grid(row=0, column=0, sticky='w', pady=(0, 8))
        detail_frame = ttk.Frame(right)
        detail_frame.grid(row=1, column=0, sticky='nsew')
        detail_frame.columnconfigure(0, weight=1)
        detail_frame.rowconfigure(0, weight=1)
        self.details = tk.Text(detail_frame, wrap='word', relief='solid', borderwidth=1, padx=12, pady=10, state='disabled')
        self.details.grid(row=0, column=0, sticky='nsew')
        detail_scroll = ttk.Scrollbar(detail_frame, orient='vertical', command=self.details.yview)
        detail_scroll.grid(row=0, column=1, sticky='ns')
        self.details.configure(yscrollcommand=detail_scroll.set)
        self.details.tag_configure('heading', font=('TkDefaultFont', 11, 'bold'), spacing1=8, spacing3=4)

        footer = ttk.Frame(root, padding=(16, 0, 16, 14))
        footer.grid(row=2, column=0, sticky='ew')
        footer.columnconfigure(1, weight=1)
        ttk.Label(footer, text='History').grid(row=0, column=0, padx=(0, 8))
        self.history_choice = tk.StringVar()
        self.history_box = ttk.Combobox(footer, textvariable=self.history_choice, state='readonly')
        self.history_box.grid(row=0, column=1, sticky='ew')
        self.replay_button = ttk.Button(footer, text='Replay', command=self.replay)
        self.replay_button.grid(row=0, column=2, padx=(8, 0))
        self.live_button = ttk.Button(footer, text='Back to live', command=self.refresh)
        self.live_button.grid(row=0, column=3, padx=(8, 0))
        self.message = tk.StringVar(value='')
        ttk.Label(footer, textvariable=self.message, wraplength=950).grid(row=1, column=0, columnspan=4, sticky='w', pady=(8, 0))
        self.set_details('Select a project to see its checks.')
        self.refresh()
        self.poll_id = self.root.after(40, self.poll)

    def close(self):
        self.closed = True
        self.root.after_cancel(self.poll_id)
        self.root.destroy()

    def request(self, report_id=None):
        self.generation += 1
        generation = self.generation
        self.message.set('Loading live workspace…' if report_id is None else f'Loading history #{report_id}…')

        def worker():
            try:
                report = self.load() if report_id is None else self.load(report_id)
            except Exception as exc:
                self.results.put((generation, 'error', str(exc), report_id))
                return
            self.results.put((generation, 'report', report, report_id))
            if report_id is None:
                try:
                    entries = self.history()
                except Exception as exc:
                    self.results.put((generation, 'history_error', str(exc), report_id))
                else:
                    self.results.put((generation, 'history', entries, report_id))

        threading.Thread(target=worker, daemon=True, name='workspace-dashboard-loader').start()

    def refresh(self):
        self.request()

    def replay(self):
        index = self.history_box.current()
        if 0 <= index < len(self.entries):
            self.request(self.entries[index][0])

    def poll(self):
        try:
            while True:
                generation, kind, value, report_id = self.results.get_nowait()
                if generation != self.generation:
                    continue
                if kind == 'error':
                    self.message.set(f'Could not load workspace: {value}')
                elif kind == 'history_error':
                    self.message.set(f'Workspace loaded; history unavailable: {value}')
                elif kind == 'history':
                    self.entries = value
                    self.history_box['values'] = [f'#{entry_id}  ·  {date}  ·  {status}' for entry_id, date, status in value]
                    self.history_choice.set('')
                    self.message.set('Live workspace. Select a saved report to replay it.' if value else 'Live workspace. No saved reports yet.')
                else:
                    self.report = value
                    mode = 'Live workspace' if report_id is None else f'Historical report #{report_id}'
                    self.summary.set(f"{mode}  ·  {value['status'].upper()}  ·  {len(value['projects'])} projects")
                    self.message.set('Loading history…' if report_id is None else 'Viewing a saved report. Back to live reloads current state.')
                    self.filter_projects()
        except queue.Empty:
            pass
        if not self.closed:
            self.poll_id = self.root.after(40, self.poll)

    def filter_projects(self, *_):
        selected = self.table.selection()
        selected_name = self.items.get(selected[0], {}).get('project') if selected else None
        self.table.delete(*self.table.get_children())
        self.items = {}
        if self.report is None:
            return
        query = self.filter.get().strip().casefold()
        match = None
        for project in self.report['projects']:
            searchable = ' '.join((project['project'], project['checkout'], project['tool_status'])).casefold()
            if query not in searchable:
                continue
            item = self.table.insert('', 'end', text=project['project'], values=(project['checkout'], project['tool_status']))
            self.items[item] = project
            if project['project'] == selected_name:
                match = item
        children = self.table.get_children()
        if match or children:
            item = match or children[0]
            self.table.selection_set(item)
            self.table.focus(item)
            self.show_selection()
        else:
            self.set_details('No projects match the filter.')

    def set_details(self, text):
        self.details.configure(state='normal')
        self.details.delete('1.0', 'end')
        self.details.insert('end', text)
        self.details.configure(state='disabled')

    def show_selection(self, _event=None):
        selection = self.table.selection()
        if not selection or selection[0] not in self.items:
            return
        project = self.items[selection[0]]
        self.details.configure(state='normal')
        self.details.delete('1.0', 'end')

        def heading(text):
            self.details.insert('end', text + '\n', 'heading')

        heading(project['project'])
        self.details.insert('end', f"Checkout: {project['checkout']}\nTools: {project['tool_status']}\n")
        heading('Tool checks')
        for tool in project['tools']:
            minimum = f"  ·  minimum {tool['minimum']}" if tool['minimum'] else ''
            self.details.insert('end', f"{tool['tool']}: {tool['status']}{minimum}\n")
        if not project['tools']:
            self.details.insert('end', 'No tool checks.\n')
        heading('Suggested next check (not executed)')
        self.details.insert('end', project['next_check'] + '\n')
        if self.report.get('extensions'):
            heading('Workspace extensions')
            for item in self.report['extensions']:
                self.details.insert('end', f"{item['name']} · {item['status']}: {item['message']}\n")
        if 'ci' in self.report:
            heading('CI snapshot')
            ci = [entry for entry in self.report['ci'] if entry['project'] == project['project']]
            if not ci:
                self.details.insert('end', 'No CI entries for this project.\n')
            for entry in ci:
                self.details.insert('end', f"{entry['workflow']}: {entry['status']}\nMain SHA: {entry['main_sha']}\n")
        self.details.configure(state='disabled')


def run(load, history):
    """Show the dashboard until closed; return zero after a normal exit."""
    root = tk.Tk()
    Dashboard(root, load, history)
    root.mainloop()
    return 0
