const formData = new FormData();
formData.append("image", file);

const res = await axios.post("http://localhost:8000/api/recognize/", formData);
