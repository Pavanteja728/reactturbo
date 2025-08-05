import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [people, setPeople] = useState([]);
  const [name, setName] = useState('');

  const fetchPeople = async () => {
    try {
      const res = await fetch('/people');
      if (!res.ok) throw new Error(`API error: ${res.status}`);
      const data = await res.json();
      setPeople(data);
    } catch (err) {
      console.error('Fetch failed:', err.message);
    }
  };

  const addPerson = async (e) => {
    e.preventDefault();
    if (!name.trim()) return;
    await fetch(`/add?name=${encodeURIComponent(name)}`);
    setName('');
    fetchPeople();
  };

  const deletePerson = async (id) => {
    await fetch(`/delete?id=${id}`);
    fetchPeople();
  };

  useEffect(() => {
    fetchPeople();
  }, []);

  return (
    <div className="App">
      <h1>People List</h1>
      <form onSubmit={addPerson}>
        <input
          value={name}
          onChange={(e) => setName(e.target.value)}
          placeholder="Enter name"
          required
        />
        <button type="submit">Add</button>
      </form>
      <ul>
        {people.map(p => (
          <li key={p.id}>
            {p.name} (id: {p.id}) <button onClick={() => deletePerson(p.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
