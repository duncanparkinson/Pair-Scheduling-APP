// Requires `make dev` running (needs DEBUG-gated /auth/test-* endpoints).

describe("Profile tag editor", () => {
  const userEmail = "profile-tags-e2e@example.com";

  beforeEach(() => {
    cy.seedTag({ name: "Python", category: "language" });
    cy.seedTag({ name: "Java", category: "language" });
    cy.loginAsTestUser({
      email: userEmail,
      name: "Profile Tags E2E",
      role: "volunteer",
    });
    cy.setUserTags({ email: userEmail, tagIds: [] });
  });

  it("lets a user add tags to their profile and persists them", () => {
    cy.visit("/profile");

    cy.contains("button", "Python").click();
    cy.contains("button", "Save tags").click();
    cy.contains("Tags saved").should("be.visible");

    cy.reload();
    cy.contains("button", "Python").should("have.class", "selected");
    cy.contains("button", "Java").should("not.have.class", "selected");
  });
});
