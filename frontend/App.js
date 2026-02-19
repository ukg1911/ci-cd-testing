import React from 'react';
// IMPORT ERROR: 'HeaderComponent' does not exist
import Header from './HeaderComponent'; 

function App() {
  return (
    <div className="App">
      <h1>RIFT Agent Test</h1>
      {/* SYNTAX ERROR: Missing closing brace for the map function */}
      { [1, 2, 3].map(item => (
        <p key={item}>{item}</p>
      ) } 
    </div>
  );
}

export default App;