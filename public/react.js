const root = ReactDOM.createRoot(document.getElementById("root"))

function App() {
  const [count, setCount] = React.useState(0)

  return React.createElement(
    "div",
    null,
    [
      React.createElement("h1", null, `Count: ${count}`),

      React.createElement(
        "button",
        {
          onClick: () => setCount(count + 1)
        },
        "Increment"
      )
    ]
  )
}

root.render(React.createElement(App))