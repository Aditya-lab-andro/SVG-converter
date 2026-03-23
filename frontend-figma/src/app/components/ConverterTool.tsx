import { useRef, useState } from "react";
import { traceImage } from "../../lib/api";

type AppStep = "upload" | "processing" | "preview";

export function ConverterTool() {
  const [step, setStep] = useState<AppStep>("upload");
  const [previewName, setPreviewName] = useState<string>("");
  const [svg, setSvg] = useState<string | null>(null);
  const [error, setError] = useState<string>("");
  const inputRef = useRef<HTMLInputElement | null>(null);

  const processFile = async (selectedFile: File) => {
    const allowedTypes = ["image/png", "image/jpeg", "image/jpg"];
    const maxSize = 10 * 1024 * 1024;

    if (!allowedTypes.includes(selectedFile.type)) {
      setError("Only PNG and JPG files are supported.");
      return;
    }

    if (selectedFile.size > maxSize) {
      setError("File size must be 10MB or less.");
      return;
    }

    setError("");
    setPreviewName(selectedFile.name);
    setStep("processing");

    try {
      const formData = new FormData();
      formData.append("file", selectedFile);
      formData.append("mode", "color");
      formData.append("threshold", "160");
      formData.append("smoothness", "1");
      formData.append("noise_removal", "1");
      formData.append("invert", "false");
      formData.append("color_count", "4");

      const res = await traceImage(formData);
      setSvg(res.svg || null);
      setStep("preview");
    } catch (err: any) {
      setError(err.message || "Something went wrong while converting.");
      setStep("upload");
    }
  };

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0];
    if (!selectedFile) return;
    await processFile(selectedFile);
  };

  const handleDrop = async (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    const selectedFile = e.dataTransfer.files?.[0];
    if (!selectedFile) return;
    await processFile(selectedFile);
  };

  const handleDragOver = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
  };

  const openFilePicker = () => {
    inputRef.current?.click();
  };

  const handleDownload = () => {
    if (!svg) return;

    const blob = new Blob([svg], { type: "image/svg+xml" });
    const url = URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = `${previewName.replace(/\.[^/.]+$/, "") || "converted"}.svg`;
    a.click();

    URL.revokeObjectURL(url);
  };

  const resetToUpload = () => {
    setStep("upload");
    setPreviewName("");
    setSvg(null);
    setError("");
    if (inputRef.current) inputRef.current.value = "";
  };

  if (step === "upload") {
    return (
      <div className="vt-page">
        <header className="vt-header">
          <div className="vt-brand">
            <div className="vt-brand-icon">◈</div>
            <span>VectorTrace</span>
          </div>
        </header>

        <main className="vt-upload-main">
          <input
            ref={inputRef}
            type="file"
            accept=".png,.jpg,.jpeg"
            className="vt-hidden-input"
            onChange={handleFileChange}
          />

          <div
            className="vt-upload-box"
            onClick={openFilePicker}
            onDrop={handleDrop}
            onDragOver={handleDragOver}
            role="button"
            tabIndex={0}
          >
            <div className="vt-upload-icon">⇪</div>
            <h1>Drag &amp; drop your image here</h1>
            <p className="vt-upload-sub">or click to upload</p>
            <p className="vt-upload-meta">Supports PNG, JPG · Max 10MB</p>
          </div>

          {error && <div className="vt-error">{error}</div>}
        </main>
      </div>
    );
  }

  if (step === "processing") {
    return (
      <div className="vt-page">
        <header className="vt-header">
          <div className="vt-brand">
            <div className="vt-brand-icon">◈</div>
            <span>VectorTrace</span>
          </div>
        </header>

        <main className="vt-preview-simple-main">
          <div className="vt-loading-card">
            <div className="vt-loader" />
            <h2>Converting your image...</h2>
            <p>Please wait while we generate the SVG preview.</p>
          </div>
        </main>
      </div>
    );
  }

  return (
    <div className="vt-page">
      <header className="vt-header">
        <div className="vt-brand">
          <div className="vt-brand-icon">◈</div>
          <span>VectorTrace</span>
        </div>
      </header>

      <main className="vt-preview-simple-main">
        <div className="vt-preview-simple-wrap">
          <div className="vt-preview-square">
            {svg ? (
              <div
                className="vt-svg-render vt-svg-render--simple"
                dangerouslySetInnerHTML={{ __html: svg }}
              />
            ) : (
              <div className="vt-empty-preview">No SVG preview available.</div>
            )}
          </div>

          <div className="vt-preview-actions">
            <button className="vt-upload-btn" onClick={resetToUpload}>
              Upload New
            </button>
            <button className="vt-download-btn" onClick={handleDownload} disabled={!svg}>
              Download SVG
            </button>
          </div>
        </div>
      </main>
    </div>
  );
}

export default ConverterTool;