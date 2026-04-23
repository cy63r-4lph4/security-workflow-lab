import { useState } from 'react'
import './App.css'

function App() {
  const [input, setInput] = useState('2 + 2')
  const result = eval(input)

  return (
    <div>
      <h1>Frontend Security Lab</h1>
      <input value={input} onChange={(e) => setInput(e.target.value)} />
      <p>Result: {String(result)}</p>
    </div>
  )
}

export default App