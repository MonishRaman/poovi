import io
import pytest


def test_file_validation_and_upload(client, user_a, user_b):
    # 1. Reject invalid file extension
    bad_ext_res = client.post(
        "/api/v1/knowledge/upload",
        files={"file": ("malicious.exe", io.BytesIO(b"MZ\x90\x00"), "application/octet-stream")},
        headers=user_a["headers"],
    )
    assert bad_ext_res.status_code == 400

    # 2. Reject empty file
    empty_res = client.post(
        "/api/v1/knowledge/upload",
        files={"file": ("empty.txt", io.BytesIO(b""), "text/plain")},
        headers=user_a["headers"],
    )
    assert empty_res.status_code == 400

    # 3. Reject corrupt PDF header
    corrupt_pdf = client.post(
        "/api/v1/knowledge/upload",
        files={"file": ("fake.pdf", io.BytesIO(b"NOT A REAL PDF FILE"), "application/pdf")},
        headers=user_a["headers"],
    )
    assert corrupt_pdf.status_code == 400

    # 4. Upload valid Markdown document (run_sync=True to verify embedding generation)
    valid_text = (
        "# Operating Systems Notes\n\n"
        "Deadlock Prevention requires eliminating one of Coffman's four conditions:\n"
        "1. Mutual Exclusion\n"
        "2. Hold and Wait\n"
        "3. No Preemption\n"
        "4. Circular Wait\n\n"
        "Banker's Algorithm is used for deadlock avoidance by verifying safe states."
    ).encode("utf-8")

    upload_res = client.post(
        "/api/v1/knowledge/upload?run_sync=true",
        files={"file": ("os_notes.md", io.BytesIO(valid_text), "text/markdown")},
        headers=user_a["headers"],
    )
    assert upload_res.status_code in (200, 202), upload_res.text
    doc_data = upload_res.json()
    doc_id = doc_data["id"]
    assert doc_data["filename"] == "os_notes.md"

    # 5. Duplicate upload returns existing ready document
    dup_upload = client.post(
        "/api/v1/knowledge/upload",
        files={"file": ("os_notes.md", io.BytesIO(valid_text), "text/markdown")},
        headers=user_a["headers"],
    )
    assert dup_upload.status_code in (200, 202)
    assert dup_upload.json()["id"] == doc_id

    # 6. User B cannot access User A's document
    get_b = client.get(
        f"/api/v1/knowledge/documents/{doc_id}",
        headers=user_b["headers"],
    )
    assert get_b.status_code == 404

    # 7. User B deletes User A's document -> fails 404
    del_b = client.delete(
        f"/api/v1/knowledge/documents/{doc_id}",
        headers=user_b["headers"],
    )
    assert del_b.status_code == 404

    # 8. User A searches knowledge base
    search_res = client.post(
        "/api/v1/knowledge/search",
        json={"query": "Banker algorithm deadlock avoidance", "limit": 3},
        headers=user_a["headers"],
    )
    assert search_res.status_code == 200
    results = search_res.json()["results"]
    assert isinstance(results, list)

    # 9. User A deletes their document
    del_a = client.delete(
        f"/api/v1/knowledge/documents/{doc_id}",
        headers=user_a["headers"],
    )
    assert del_a.status_code == 200

    # 10. Verify document is gone
    get_deleted = client.get(
        f"/api/v1/knowledge/documents/{doc_id}",
        headers=user_a["headers"],
    )
    assert get_deleted.status_code == 404

