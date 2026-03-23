export async function traceImage(formData: FormData) {
    const response = await fetch("http://127.0.0.1:8000/api/trace", {
      method: "POST",
      body: formData,
    });
  
    if (!response.ok) {
      let message = "Failed to process image";
      try {
        const error = await response.json();
        message = error.detail || message;
      } catch {
        // ignore json parse error
      }
      throw new Error(message);
    }
  
    return response.json();
  }