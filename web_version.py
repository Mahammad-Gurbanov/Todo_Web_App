import streamlit as st
import file_functions as ff


def add_todo():
    new_todo = st.session_state['new_todo'] + '\n'
    _todos = ff.get_todos()
    _todos.append(new_todo)
    ff.write_todos(_todos)
    st.session_state['new_todo'] = ''

st.title("My Todo App")
st.subheader("This is my first webb app, and I'm really excited")
st.write("*Made by Mahammad Gurbanov, on December 26th, 2025*")

st.subheader("**Todos**")
todos = ff.get_todos()
for idx, todo in enumerate(todos):
    is_completed = st.checkbox(todo, key=f'Todo Item: {idx}')
    if is_completed:
        todos.pop(idx)
        del st.session_state[f'Todo Item: {idx}']
        ff.write_todos(todos)
        st.rerun()


st.text_input(label=' ', placeholder='Add a new todo...', key='new_todo',
              on_change=add_todo)

