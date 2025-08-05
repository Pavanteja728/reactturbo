import React from "react";

export default function UncontrolledInput() {
  const ref = React.useRef();
  return (
    <div>
      <input defaultValue="John" ref={ref} />
      <button onClick={() => alert(ref.current.value)}>Show</button>
    </div>
  );
}

